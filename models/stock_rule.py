from odoo import models, fields, api


class StockRule(models.Model):
    _inherit = "stock.rule"

    def _prepare_mo_vals(self, product_id, product_qty, product_uom, location_dest_id, name, origin, company_id, values,bom):
        vals = super()._prepare_mo_vals(product_id, product_qty, product_uom, location_dest_id, name, origin,company_id, values, bom)
        sale_line_id = values.get('sale_line_id')

        if sale_line_id:
            sale_line = self.env['sale.order.line'].browse(sale_line_id)

            vals.update({
                'custom_field_from_so_to_mo':sale_line.order_id.custom_field_from_so_to_mo
            })
        return vals
