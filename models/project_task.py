from odoo import models, fields, api


class ProjectTask(models.Model):
    _inherit = 'project.task'

    custom_field_to_projecttask = fields.Char(string="project task")

    @api.model_create_multi
    def create(self, vals_list):
        import traceback
        traceback.print_stack()
        return super().create(vals_list)
