from odoo import models, fields

class StockWizard(models.TransientModel):
    _name = 'stock.wizard'


    line_ids = fields.One2many('stock.wizard.line', 'wizard_id')