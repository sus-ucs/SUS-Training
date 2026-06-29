from odoo import  models, fields, api

class ProjectProject(models.Model):
    _inherit = 'project.project'

    custom_field_to_projecttask =fields.Char(string="project task")
