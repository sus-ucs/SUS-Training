from docutils.nodes import warning
from odoo import models, fields


class ProductProduct(models.Model):
    _inherit = 'product.product'

    # def action_stock_availability(self):
    #     vals_lines = []
    #     for product in self:
    #         on_hand = product.qty_available
    #         reserved = product.outgoing_qty
    #         available = on_hand - reserved
    #
    #         if available < 10:
    #             status = "warning"
    #         else:
    #             status = "available"
    #
    #         vals_lines.append((0, 0, {
    #             'product_id': product.id,
    #             'on_hand': on_hand,
    #             'reserved': reserved,
    #             'available': available,
    #             'status': status,
    #         }))
    #     wizard = self.env['stock.wizard'].create({'line_ids': vals_lines})
    #     return {
    #         'type': 'ir.actions.act_window',
    #         'res_model': 'stock.wizard',
    #         'view_mode': 'form',
    #         'res_id': wizard.id,
    #         'target': 'new',
    #     }
