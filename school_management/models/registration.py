from odoo import models, fields, api

class Registration(models.Model):
    _name = 'school.registration'
    _description = 'Registration'
    _inherits = {'res.partner':'partner_id'}
    _rec_name = 'name'

    name=fields.Char(string='Name')
    partner_id = fields.Many2one('res.partner',string='Partner' , required=True, ondelete='cascade',default=lambda self: self.env.user.partner_id.id)
    registration_no = fields.Char(string='Registration Number', readonly=True)
    state = fields.Selection([('draft','Draft'),('in_progress', 'In_progress'),('done', 'Done'),],default='draft', string='Status')
    done_count_registrations = fields.Integer(compute='_count_registrations')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('registration_no', 'New')=='New':
                vals['registration_no'] = self.env['ir.sequence'].next_by_code('school.registration')
        records = super(Registration, self).create(vals_list)
        return records

    def state_draft(self):
        self.write({'state':'in_progress'})

    def state_in_progress(self):
        self.write({'state':'done'})

    def state_done(self):
        pass

        # for rec in registrations:
        #     print("ID",rec.id)
        #     print("Registration_no",rec.registration_no)

    def _count_registrations(self):
        for reg in self:
            reg.done_count_registrations = self.env['school.registration'].search_count([('state','=','done')])

    def action_view_registrations(self):
        registrations = self.env['school.registration'].search([('state','=','done')])
        return {
            'type':'ir.actions.act_window',
            'res_model':'school.registration',
            'view_mode':'list,form',
            'domain': [('id', 'in', registrations.ids)],
            'target':'current',
        }
    
    def open_registration_form(self):
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'school.student',
            'view_mode':'form',
            'target': 'New',
        }