from odoo import models, fields

class CrmLead(models.Model):
    _inherit = 'crm.lead'

    college = fields.Char(string="College")

    def _prepare_opportunity_quotation_context(self):
        self.ensure_one()
        context = super()._prepare_opportunity_quotation_context()

        context.update({
            'default_college':self.college,
        })

        return context
