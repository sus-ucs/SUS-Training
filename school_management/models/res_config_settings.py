from odoo import fields,models

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    passing_marks = fields.Integer(string="Default Passing Marks", config_parameter="school.passing_marks",default=40.0)
    maximum_allowed_discount_percentage = fields.Float(string='Max Discount percentage', config_parameter="school_management.maximum_allowed_discount_percentage",default=15)
