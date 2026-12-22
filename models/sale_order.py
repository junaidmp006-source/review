from odoo import models, fields,api
from odoo.exceptions import ValidationError


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def action_import_lines(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'upload files',
            'res_model': 'upload.file.wizard',
            'view_mode': 'form',
            'target': 'new',
        }

