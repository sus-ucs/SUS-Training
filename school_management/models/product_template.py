from odoo import models, fields, api

class ProductTemplate(models.Model):
    _inherit = 'product.template'
    #
    # history_sale_line_ids = fields.One2many('sale.order.line', 'product_tmpl_id', string="sale_history",
    #                                     compute='_compute_history_line_ids')

    history_sale_line_ids = fields.Many2many('sale.order.line', string="sale_history",
                                        compute='_compute_history_line_ids')
    history_purchase_line_ids = fields.Many2many('purchase.order.line', string="purchase_history",
                                                 compute='_compute_historys_line_ids')

    @api.depends()
    def _compute_history_line_ids(self):
        for product in self:
            sale_lines = self.env['sale.order.line'].search(
                [('product_id.product_tmpl_id', '=', product.id),('state','=','sale')], order = 'create_date desc', limit=5)
            product.history_sale_line_ids = sale_lines

    @api.depends()
    def _compute_historys_line_ids(self):
        for product in self:
            sale_lines = self.env['purchase.order.line'].search(
                [('product_id.product_tmpl_id', '=', product.id),('state','=','purchase')], order = 'create_date desc', limit=5)
            product.history_purchase_line_ids = sale_lines

    def action_stock_availability(self):
        vals_lines = []
        for product in self:
            on_hand = product.qty_available
            reserved = product.outgoing_qty
            available = on_hand - reserved

            if available < 10:
                status = "warning"
            else:
                status = "available"

            vals_lines.append((0, 0, {
                'product_id': product.id,
                'on_hand': on_hand,
                'reserved': reserved,
                'available': available,
                'status': status,
            }))
        wizard = self.env['stock.wizard'].create({'line_ids': vals_lines})
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'stock.wizard',
            'view_mode': 'form',
            'res_id': wizard.id,
            'target': 'new',
        }
