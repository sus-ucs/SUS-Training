from odoo import models, fields

class StockMove(models.Model):
    _inherit = 'stock.move'

    notes = fields.Char(string='Notes')

    def _get_new_picking_values(self):
        move = self[0]
        vals = super()._get_new_picking_values()
        vals['notes'] = move.notes
        return vals

    description = fields.Char(string='Description')
    text = fields.Char(string='Text')