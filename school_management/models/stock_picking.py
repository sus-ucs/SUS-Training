from odoo import models, fields

class StockPicking(models.Model):
    _inherit = 'stock.picking'

    notes = fields.Char(string='Notes')
    description = fields.Char(string='Description')
    