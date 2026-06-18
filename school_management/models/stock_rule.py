from odoo import models

class StockRule(models.Model):
    _inherit = 'stock.rule'

    def _get_stock_move_values(self,product_id,product_qty,product_uom,location_id,name, origin, company_id,values,):

        vals = super()._get_stock_move_values(product_id, product_qty, product_uom, location_id, name, origin, company_id, values)
        vals['notes'] = values.get('notes')
        vals['description'] = values.get('description')
        vals['text'] = values.get('text')
        return vals