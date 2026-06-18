from odoo import fields, models
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    _inherit = ['sale.order', 'mail.thread', 'mail.activity.mixin']

    notes = fields.Char(string='Notes')
    amount = fields.Float(string='Amount')
    description = fields.Char(string='Description')
    text = fields.Char(string='Text')
    college = fields.Char(string='College')

    def _prepare_picking(self):
        res = super()._prepare_picking()
        res.update({
            'notes': self.notes,
        })
        return res

    def _prepare_invoice(self):
        invocie_vals = super(SaleOrder, self)._prepare_invoice()
        invocie_vals['amount'] = self.amount
        return invocie_vals

    def action_update_quantities_wizard(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Update Quantaties',
            'res_model': 'sale.order.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'active_id': self.id, }
        }

    state = fields.Selection(
        selection_add=[('l1', 'Approval L1'), ('l2', 'Approval L2'), ('l3', 'Approval L3'), ('approved', 'Approved'),
                       ('refused', 'Refused'), ],
        ondelete={'l1': 'set default', 'l2': 'set default', 'l3': 'set default', 'approved': 'set default',
                  'refused': 'set default', })

    approval_log = fields.Text(string='Log')

    def _check_discount(self):
        param = self.env['ir.config_parameter'].sudo()
        maximum_allowed_discount_percentage = float(
            param.get_param('school_management.maximum_allowed_discount_percentage', 15))

        for order in self:
            for line in order.order_line:
                if line.discount > maximum_allowed_discount_percentage:
                    return True
        return False

    def action_confirm(self):
        if self._check_discount():
            self.state = 'l1'
            self._log_approval('system', 'sent for approval')
            return True
        return super().action_confirm()

    def _log_approval(self, level, action):
        for order in self:
            now = fields.Datetime.now()
            user = self.env.user.name
            message = (f"\n[{now}] "f"{level} - {action} " f"by {user}")
            order.approval_log = (order.approval_log or '') + message

    def action_approve_l1(self):
        if not self.env.user.has_group('school_management.group_app_l1'):
            raise UserError("Only L1 can approve.")
        for order in self:
            order.state = 'l2'
            order._log_approval('L1', 'APPROVED')

    def action_approve_l2(self):
        if not self.env.user.has_group('school_management.group_app_l2'):
            raise UserError("Only L2 can approve.")
        for order in self:
            order.state = 'l3'
            order._log_approval('L2', 'APPROVED')

    def action_approve_l3(self):
        if not self.env.user.has_group('school_management.group_app_l3'):
            raise UserError("Only L3 can approve.")
        for order in self:
            order.state = 'approved'
            order._log_approval('L3', 'APPROVED')
            super(SaleOrder, order).action_confirm()

    def action_refuse(self):
        for order in self:
            if order.state == 'l1':
                if not self.env.user.has_group('school_management.group_app_l1'):
                    raise UserError("Only L1 can refuse")
            elif order.state == 'l2':
                if not self.env.user.has_group('school_management.group_app_l2'):
                    raise UserError("Only L2 can refuse")
            elif order.state == 'l3':
                if not self.env.user.has_group('school_management.group_app_l3'):
                    raise UserError("Only L3 can refuse")
            else:
                raise UserError("Order is not in approval")

            current_state = order.state
            order.write({'state': 'draft'})
            order._log_approval(current_state.upper(), 'REFUSED')

    def action_bulk_confirm_quatations(self):
        confirmed = 0
        skipped = []
        for order in self:
            if (order.state != 'sale' and order.partner_id and len(order.order_line) > 0):
                order.action_confirm()
                confirmed = confirmed + 1
            else:
                skipped.append(order.name)

        message = ("confirmed quatation: " + str(confirmed))
        message = message + "\nskipped quatation: \n"
        message = message + "\n".join(skipped)
        raise UserError(message)
