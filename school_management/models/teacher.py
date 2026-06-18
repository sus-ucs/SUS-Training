from odoo import fields, models, api
from odoo.exceptions import ValidationError
from datetime import date

class School(models.Model):
    _name = 'school.teacher'
    _description = 'Teacher'
    _inherit = ['mail.thread','mail.activity.mixin']

    name = fields.Char(string="Teacher Name", tracking=True)
    employeeCode = fields.Char(string="Employee Code", tracking=True)
    experience = fields.Char(string="Experience")
    salary = fields.Float(string="Salary")
    qualification = fields.Selection(
        [('graduate', 'Graduate'),
         ('postgraduate', 'Post Graduate'),
         ('phd','PHD')],
        string="Qualification",
        default='graduate',
        tracking=True
    )
    joining_date = fields.Date(string="Joining Date")
    lastLogin = fields.Datetime(string="Last Login Date", tracking=True)
    certificate = fields.Binary(string="Certificate")
    school_id = fields.Many2one('school.school',string="School")
    subject_ids = fields.Many2many('school.subject','subject_teacher_rel','teacher_id','subject_id',string="Subjects")

    @api.onchange('qualification')
    def _onchange_qualification(self):
        if self.qualification == 'graduate':
            self.salary = '50000'
        if self.qualification == 'postgraduate':
            self.salary = '60000'
        if self.qualification == 'phd':
            self.salary = '80000'

    @api.constrains('joining_date')
    def _check_joining_date(self):
        for date in self:
            if date.joining_date and date.joining_date > date.today():
                raise ValidationError("Joining Date cannot be greater than today")

    def unlink(self):
        for subject in self:
            if subject.subject_ids:
                raise ValidationError("Teacher cannot be deleted....")
        return super().unlink()
    