from odoo import models, fields

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    description = fields.Char(string='Descffription')
    text = fields.Char(string='Text')
    update_quantaties = fields.Float(string='Update quantaties')
    college = fields.Char(string='College')

    def _prepare_procurement_values(self):
        values = super()._prepare_procurement_values()

        values['notes'] = self.order_id.notes
        values['description'] = self.order_id.description
        values['text'] = self.text
        return values
