from odoo import models

class PurchaseConfirmWizard(models.TransientModel):
    _name = 'purchase.confirm.wizard'
    _description = 'Purchase Confirm Wizard'

    def confirm_action(self):
        active_id = self.env.context.get('active_id')
        order = self.env['purchase.order'].browse(active_id)
        order.action_approve()