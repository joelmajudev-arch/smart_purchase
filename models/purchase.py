from odoo import models, fields
from odoo.exceptions import ValidationError

class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    approval_state = fields.Selection([
        ('draft', 'Draft'),
        ('approved', 'Approved')
    ], default='draft')

    def action_open_wizard(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Confirm Approval',
            'res_model': 'purchase.confirm.wizard',
            'view_mode': 'form',
            'target': 'new',
        }

    def action_approve(self):
        for rec in self:
            if not rec.order_line:
                raise ValidationError("Add at least one product before approving!")
            rec.approval_state = 'approved'

    def button_confirm(self):
        for rec in self:
            if rec.approval_state != 'approved':
                raise ValidationError("You must approve before confirming!")
        return super().button_confirm()