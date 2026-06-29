from odoo import models, fields

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    def _timesheet_create_task_prepare_values(self, project):
        vals = super()._timesheet_create_task_prepare_values(project)
        print("method called")
        print("values:", self.order_id.custom_field_to_projecttask)
        vals.update({
            'custom_field_to_projecttask': self.order_id.custom_field_to_projecttask,
        })
        print("FINAL VALS:", vals)
        return vals
