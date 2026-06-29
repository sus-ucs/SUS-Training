from odoo import models, api, fields


class MrpProduction(models.Model):
    _inherit = "mrp.production"

    @api.model_create_multi
    def create(self, vals_list):
        import traceback
        traceback.print_stack()
        print('------------------>vals', vals_list)
        return super().create(vals_list)

    custom_field_from_so_to_mo = fields.Char(string="SO MO")
    mo_status = fields.Char(string="Status", compute='_compute_mo_status')

    def _get_children(self):
        res = super()._get_children()
        print("Result:", res)
        print("IDs:", res.ids)
        print("Names:", res.mapped('name'))
        return res

    def _compute_mo_status(self):
        sun_dict = dict(self._fields['state'].selection)
        for mo in self:
            child_mo = mo._get_children()

            mo.mo_status = ",".join(sun_dict.get(child.state)
                                    for child in child_mo)
            