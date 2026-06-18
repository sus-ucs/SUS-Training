from odoo import fields, models

class StudentRegistration(models.TransientModel):
    _name = 'student.registration.wizard'
    _description = 'Student Registration Wizard'

    name = fields.Char(string='Name')
    school_id = fields.Many2one('school.school')

    def action_create_student(self ):
        self.env['school.student'].create({
            'name': self.name,
        })
