from cryptography.x509.verification import Subject
from odoo import models, api, fields

class School(models.Model):
    _name = 'school.subject'
    _description = 'Subject'
    _inherit = ['mail.thread','mail.activity.mixin']

    name = fields.Char(string="Subject Name")
    subject_code = fields.Char(string="Subject Code")
    max_marks = fields.Integer(string="Max Marks", default=100, store=True)
    passing_marks = fields.Integer(string="Passing Marks",compute='_compute_passing_marks',default=40)
    subject_type = fields.Selection([('theory', 'Theory'),('practical', 'Practical')],string="Subject Type")
    school_ids = fields.Many2many('school.school', 'school_subject_id', 'subject_id', 'school_id', string='Schools')
    teacher_ids = fields.Many2many('school.teacher','teacher_subject_id', 'subject_id', 'teacher_id',string="Teachers")
    teacher_count = fields.Integer(string="Teacher Count",compute='_compute_teacher_count')

    # @api.depends('max_marks')
    # def _compute_max_marks(self):
    #     for rec in self:
    #         rec.passing_marks = int(rec.max_marks * 0.40)

    @api.depends()
    def _compute_passing_marks(self):
        marks = self.env['ir.config_parameter'].sudo().get_param('school.passing_marks',default='40')
        for Pmarks in self:
            Pmarks.passing_marks = int(marks)

    def _compute_teacher_count(self):
        for teacher_info in self:
            teacher_info.teacher_count = self.env['school.teacher'].search_count([('subject_ids','in',teacher_info.id)])

    def action_view_subject(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Teacer',
            'res_model': 'school.teacher',
            'view_mode': 'list,form',
            'domain': [('subject_ids','in',self.ids)],
            'target': 'current'
        }
