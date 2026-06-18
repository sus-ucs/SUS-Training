from odoo import models, fields, api
from odoo.exceptions import ValidationError
import re
import logging
_logger = logging.getLogger(__name__)

class School(models.Model):
    _name = "school.school"
    _description = "School"
    _rec_name = 'name'

    name = fields.Char(string='School Name', required=True)
    code = fields.Char(string='School Code',default='New',size=10)
    address = fields.Text(string='Address')
    phone = fields.Char(string='Phone')
    email = fields.Char(string='Email')
    _unique_email = models.Constraint('UNIQUE(email)', 'this email already exists')
    currency_id = fields.Many2one('res.currency')
    fees = fields.Monetary(string='Fees')
    school_category = fields.Selection([
        ('primary', 'Primary School'),
        ('middle', 'Middle School'),
        ('private', 'Secondary School'),
    ],
        string='School Category',
        default='primary',)
    school_img = fields.Binary(string='School Image')
    is_active = fields.Boolean(string='Is Active')
    student_ids = fields.One2many('school.student','school_id',string='Students')
    teacher_ids =fields.One2many('school.teacher','school_id',string='Teachers')
    subject_ids = fields.Many2many('school.subject', 'school_subject_id', 'school_id', 'subject_id',
                                 string='Subjects')
    view_schools = fields.Integer(string='View Schools', compute='_compute_school_count')

    @api.constrains('fees')
    def _check_fees(self):
        for school_fees in self:
            if school_fees.fees<=5000:
                raise ValidationError("The fees should not be less than 50000 ")

    @api.constrains('phone')
    def _verify_phone(self):
        for school_phone in self:
            if school_phone.phone:
                if not school_phone.phone.isdigit():
                    raise ValidationError(("The Phone must be a sequence of digits."))
                if len(school_phone.phone) != 10:
                    raise ValidationError(("The Phone must be a sequence of 10 digits."))

    # @api.constrains('phone')
    # def _check_phone_format(self):
    #     for rec in self:
    #         if rec.phone:
    #             if not(re.match(r'^[0-]9\d{10}$', rec.phone)):
    #                 raise ValidationError("The phone number must be valid.")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('code') or vals.get('code') == 'New':
                vals['code'] = self.env['ir.sequence'].next_by_code('school.school') or 'New'

        records = super(School, self).create(vals_list)
        return records

    student_count = fields.Integer(string='Student Count', compute='_compute_student_count')
    @api.depends('student_ids')
    def _compute_student_count(self):
        for school_info in self:
            school_info.student_count = len(school_info.student_ids)

    teacher_count = fields.Integer(string='Teacher Count', compute='_compute_teacher_count')
    @api.depends('teacher_ids')
    def _compute_teacher_count(self):
        for school_info in self:
            school_info.teacher_count = len(school_info.teacher_ids)

    def search_schools(self):
        schools = self.env['school.school'].search([])
        for school_info in schools:
            _logger.info("ID: %s | NAME: %s " ,school_info.id,school_info.name)

    def _compute_school_count(self):
        for school_info in self:
            school_info.view_schools = self.env['school.school'].search_count([])

    def action_view_schools(self):
        schools = self.env['school.school'].search([])
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'school.school',
            'view_mode': 'list,form',
            'domain':[('id', 'in', schools.ids)],
            'target':'current'
        }