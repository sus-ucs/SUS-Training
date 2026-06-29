from operator import truediv

from odoo import models, fields, api
from datetime import timedelta, date


class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    join_date = fields.Date(string="Join Date")
    probation_end_date = fields.Date(string="Probation End Date", compute='_compute_join_date', store=True)
    probation_status = fields.Selection([
        ('probation', 'In Probation'),
        ('confirmed', 'Confirmed'),
        ('terminated', 'Terminated'),
    ], default='probation', string="Probation Status")

    @api.depends('join_date')
    def _compute_join_date(self):
        for employee in self:
            if employee.join_date:
                employee.probation_end_date = (employee.join_date + timedelta(days=90))
            else:
                employee.probation_end_date = False

    @api.model
    def _cron_probation_status(self):
        today = fields.Date.today()
        employees = self.search([('probation_status', '=', 'probation'),
                                 ('probation_end_date', '<=', today)])
        print("--------------->>>>>>>>>>>>>:", employees.ids)
        employees.write({'probation_status':'confirmed'})

    def action_terminated(self):
        self.probation_status = 'terminated'

    left_probation_days = fields.Integer(string='Probation Left Days', compute='_compute_left_probation_days', store=True)

    @api.depends('probation_status', 'probation_end_date')
    def _compute_left_probation_days(self):
        today = fields.Date.today()
        for employee in self:
            if (employee.probation_status == 'probation' and employee.probation_end_date):
                days = (employee.probation_end_date - today).days
                employee.left_probation_days = days
            else:
                employee.left_probation_days = 0

    def action_view_probation(self):
        return True
        # self.ensure_one()
        # return {
        #     'type': 'ir.actions.act_window',
        #     'res_model': 'hr.employee',
        #     'view_mode': 'form',
        #     'res_id': self.id,
        #     'target': 'current',
        # }




