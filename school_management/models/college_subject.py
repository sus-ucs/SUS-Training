from odoo import models, fields

class CollegeSubject(models.Model):
    _name = 'college.subject'
    _inherit = 'school.subject'
    _description = 'College Subject'

    semester = fields.Selection([('semester 1', 'Semester 1'),('2', 'Semester 2'),('3', 'Semester 3'),],string="Semester")
    credits = fields.Integer(string="Credits")
    is_practical = fields.Boolean(string="Is practical")
    school_ids = fields.Many2many('school.school', 'college_subject_school_id', 'college_subject_id', 'school_id',string='Schools')
    teacher_ids = fields.Many2many('school.teacher', 'college_teacher_subject_id', 'college_subject_id', 'teacher_id',string="Teachers")