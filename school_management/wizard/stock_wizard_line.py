from odoo import models, fields

class StockWizardLine(models.TransientModel):
    _name = 'stock.wizard.line'

    wizard_id = fields.Many2one('stock.wizard')
    product_id = fields.Many2one('product.product')
    on_hand = fields.Float()
    reserved = fields.Float()
    available = fields.Float()
    status = fields.Text()