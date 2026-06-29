from odoo import fields, models
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    _inherit = ['sale.order', 'mail.thread', 'mail.activity.mixin']

    custom_field_to_projecttask = fields.Char(string="project task")
    custom_field_from_so_to_mo = fields.Char(string="SO MO")