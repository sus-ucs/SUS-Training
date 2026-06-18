from odoo import models, fields

class SaleOrderWizardLine(models.TransientModel):
    _name = 'sale.order.wizard.line'
    _description = 'Sale Order Quantity Wizard Line'

    wizard_id = fields.Many2one('sale.order.wizard')
    sale_order_line_id = fields.Many2one(  'sale.order.line')
    product_id = fields.Many2one('product.product',string='Product')
    quantity = fields.Float(  string='Current Quantity')
    price_unit = fields.Float( string='Unit Price')
    price_subtotal = fields.Char(string='Amount')
