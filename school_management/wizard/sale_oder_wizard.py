from odoo import fields, models, api

class SaleOrderWizard(models.TransientModel):
    _name = 'sale.order.wizard'
    _description = 'Sale Order Wizard'

    update_all_sol_qty = fields.Boolean()
    update_quantaties = fields.Float(string='Update Quantaties')
    sale_order_id = fields.Many2one('sale.order')
    line_ids = fields.One2many('sale.order.wizard.line','wizard_id', string='Lines')

    @api.model
    def default_get(self, fields_list):
        res = super().default_get(fields_list)
        active_id = self.env.context.get('active_id')
        if active_id:
            sale_order = self.env['sale.order'].browse(active_id)
            print("sale_order",sale_order)
            line_vals = []
            for line in sale_order.order_line:
                line_vals.append((0, 0, {
                    'sale_order_line_id': line.id,
                    'product_id': line.product_id.id,
                    'quantity': line.product_uom_qty,
                    'price_unit': line.price_unit,
                    'price_subtotal': line.price_subtotal,
                }))
            res.update({
                'sale_order_id': sale_order.id,
                'line_ids': line_vals,
            })
        return res

    def action_update(self):
        if self.update_all_sol_qty:
            self.sale_order_id.order_line.write({'product_uom_qty': self.update_quantaties})
        else:
            for wizard_line in self.line_ids:
                sale_line = self.sale_order_id.order_line.filtered(
                    lambda l: l.product_id.id == wizard_line.product_id.id)
                if sale_line:
                    sale_line.write({'product_uom_qty': wizard_line.quantity,})
        return {'type': 'ir.actions.act_window_close'}