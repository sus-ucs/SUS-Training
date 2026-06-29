from odoo import models


class IrActionsReport(models.Model):
    _inherit = 'ir.actions.report'

    def search(self, domain=None, offset=0, limit=None, order=None):
        reports = super().search(
            domain,
            offset=offset,
            limit=limit,
            order=order
        )

        if not self.env.user.has_group(
                'custom_invoie_report.group_custom_invoice_user'
        ):
            reports = reports.filtered(
                lambda r: r.id != self.env.ref(
                    'custom_invoie_report.action_report_custom_invoice'
                ).id
            )

        return reports
