from datetime import date
from datetime import datetime

from babel import messages
from odoo import models, fields, api
from odoo.exceptions import ValidationError
import logging

from odoo.orm.fields_temporal import Datetime

_logger = logging.getLogger(__name__)


class School(models.Model):
    _name = 'school.student'
    _description = 'student'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # name = fields.Char(string='Student', tracking=True, size=20, copy=False,
    #                    help='enter the student name', translate=True, )
    user_id = fields.Many2one('res.users', string='Student Name')
    dob = fields.Date(string='DOB', tracking=True)
    age = fields.Integer(string='Age', tracking=True, compute='_compute_age', inverse='_inverse_age')
    roll = fields.Integer(string='Roll No', tracking=True)
    _check_roll = models.Constraint('CHECK (roll >= 0)', 'roll canot be negative')
    email = fields.Char(string='Email', tracking=True)
    percentage = fields.Float(string='Percentage')
    _check_percentage = models.Constraint('CHECK (percentage >= 0)', 'percentage canot be negative')
    remarks = fields.Text(string='Remarks')
    gender = fields.Selection([('male', 'male'), ('female', 'female')], string='gender', default='male')
    photo = fields.Image(string='Photo')
    id_proof = fields.Binary(string='Proof')
    admission_datetime = fields.Date(string='Admission Date', default=fields.Date.today())
    html = fields.Html(string='HTML')
    is_active = fields.Boolean(string='Is Active')
    school_id = fields.Many2one('school.school', string='School', ondelete='restrict')
    partner_id = fields.Many2one('res.partner', string='Partner', default=lambda self: self.env.user.partner_id.id)
    standered = fields.Integer(string='standered')

    @api.model
    def name_create(self, user_id):
        student_info = self.create({
            'name': user_id,
            'roll': False,
        })
        return student_info.id, student_info.display_name

    # def name_get(self):
    #     result = []
    #     for studentinfo in self:
    #         name = f"{studentinfo.name} ({studentinfo.roll})"
    #         result.append((studentinfo.id, name))
    #     return result

    @api.depends('user_id', 'roll')
    def _compute_display_name(self):
        for student_info in self:
            student_info.display_name = f"[{student_info.user_id}] {student_info.roll}"

    @api.depends('dob')
    def _compute_age(self):
        for rec in self:
            if rec.dob:
                today = date.today()
                rec.age = today.year - rec.dob.year
            else:
                rec.age = 0

    def _inverse_age(self):
        for rec in self:
            if rec.age:
                today = date.today()
                rec.dob = date(today.year - rec.age, today.month, today.day)

    # @api.constrains('roll')
    # def _check_roll(self):
    #     for rec in self:
    #         if rec.roll<0:
    #             raise ValidationError("roll no canot be negative")

    @api.model
    def default_get(self, vals):
        res = super(School, self).default_get(vals)
        res['is_active'] = True
        return res

    # @api.model
    # def create(self, vals_list):
    #     for vals in vals_list:
    #         vals['name'] = "ROOT"
    #     res = super(School, self).create(vals_list)
    #     return res
    #
    # def write(self, vals):
    #     print("\n\n vals  write >>>>>>>>>>", vals)
    #     vals['name'] = "sunil"
    #     res = super(School, self).write(vals)
    #     print("\n\n res  write >>>>>>>>>>", res)
    #     return res

    def search_students(self):
        students = self.env['school.student'].search([], limit=3)
        for student_info in students:
            _logger.info("ID: %s | NAME: %s", student_info.id, student_info.display_name)
        # ids = students.mapped('id')
        # names = students.mapped('name')

    def search_studentss(self):
        students = self.env['school.student'].search([('gender', '=', 'male')])
        for student_info in students:
            _logger.info("ID: %s | NAME: %s GENDER: %s", student_info.id, student_info.user_id, student_info.gender)

    def filtered_male_students(self):
        students = self.env['school.student'].search([])
        male_students = students.filtered(lambda student: student.gender == 'male')
        for student_info in male_students:
            _logger.info("ID: %s | NAME: %s GENDER: %s", student_info.id, student_info.nauser_idme, student_info.gender)

    def search_count_stu(self):
        students = self.env['school.student'].search_count([('gender', '=', 'male')])
        _logger.info("total students: %s", students)

    def browse_student(self):
        students = self.env['school.student'].browse(7)
        data = students.read(['id', 'name'])
        _logger.info("Data: %s", data)
        _logger.info("Student ID: %s, Student Name: %s", students.id, students.display_name)

    def delete_student(self):
        student = self.env['school.student'].browse(32)
        if not student.exists():
            _logger.warning("Student not exits")
            return
        student.unlink()
        _logger.info("Student deleted")

    def mapped_student_emails(self):
        students = self.env['school.student'].search([])
        emails = students.mapped('email')
        _logger.info("emails: %s", emails)

    def action_standered_change(self):
        for student in self:
            if student.standered == 10:
                student.standered = 11
            elif student.standered == 11:
                student.standered = 12
            elif student.standered == 12:
                student.standered = 13

    def send_birthday_wishes(self):
        today = fields.Date.today()
        students = self.search([])

        for student in students:
            if student.dob:
                if (
                        student.dob.day == today.day and student.dob.month == today.month
                ):
                    template = self.env.ref('school_management.mail_template_birthday_wish_template')
                    template.send_mail(student.id, force_send=True)
