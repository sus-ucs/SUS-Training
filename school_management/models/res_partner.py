from odoo import models, fields, api


class ResPartner(models.Model):
    _inherit = 'res.partner'

    student_id = fields.Many2one('school.student', string="Select Student")
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female')], string="Gender")
    hobbies = fields.Char(string="Hobbies")
    is_active = fields.Boolean(string="Is Active")

    @api.model
    def send_good_morning_user(self):
        partners = self.env['res.partner'].search([('is_active','=',True)])
        for partner in partners:
            body = f"Good Morning  {partner.name} ! Have a good day !"
            partner.message_post(body=body)

    # @api.model
    # def send_good_morning_jaydev(self):
    #     partners = self.env['res.partner'].search([('name', '=', 'jaydev')], limit=1)
    # partners = self.env.user.partner_id
    #       for partner in partners:
    #         body = f"Good Morning  {partner.name}  bhaiiii ! Have a good day !"
    #         partner.message_post(body=body)
