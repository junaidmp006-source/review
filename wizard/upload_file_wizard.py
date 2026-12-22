from odoo import models, fields ,_,Command
from odoo.exceptions import UserError

import openpyxl
import base64
from io import BytesIO


class ComponentSubstitutionWizard(models.TransientModel):
    _name='upload.file.wizard'
    _description = 'Upload File Wizard'

    order_id = fields.Many2one('sale.order',string='Order',required=True,
                               default=lambda self: self.env.context.get('active_id'))

    upload_file = fields.Binary(string='Upload file')


    def action_upload_files(self):
        self.ensure_one()
        # if not self.upload_file or not self.upload_file.endswith('.xlsx'):
        #     raise UserError(_("Please upload a valid .xlsx file."))
        # try:
        file_content=base64.b64decode(self.upload_file)
        wb = openpyxl.load_workbook(filename=BytesIO(file_content), read_only=True)
        ws = wb.active

        products=self.env['product.product']
        uoms=self.env['uom.uom']

        for row_idx, record in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
            if not any(record):
                continue

            product_val= record[0]
            qty= record[1]
            uom_val= record[2]
            description_val= record[3]
            unit_price= record[4]
            reference=record[5]

            print(product_val)

            # product=products.search([('display_name','=',product_val)])

            product = products.search([('default_code', '=', str(reference).strip())])
            print(product)
            uom=uoms.search([('name','=',uom_val)])
            print(product,"p",qty,"q",uom,"u",description_val,'price',unit_price)

            exisitng_line = self.order_id.order_line.filtered(lambda l: l.product_id.id == product.id)
            print("exist",exisitng_line)

            if exisitng_line:
                exisitng_line[0].product_uom_qty += qty
            else:
                self.order_id.order_line=[
                        Command.create({
                            'product_id': product.id,
                            'product_uom_qty': qty,
                            'product_uom_id' : uom.id,
                            'name': description_val,
                            'price_unit': unit_price,
                        })]


            # for row_idx,
            # for record in ws.iter_rows(min_row=2, max_row=None, min_col=None,max_col=None, values_only=True):
            #     print("record", record)

        # except:
        #     raise UserError('Please insert a valid file')





    #
    #
    # def action_manufacture(self):
    #     for line in self.line_ids:
    #         shortage_product_line = self.production_id.all_move_raw_ids.filtered(
    #             lambda m: m.product_id == line.shortage_product_id)
    #         if shortage_product_line:
    #             shortage_product_line.write({
    #                 'product_id': line.alternatives,
    #             })
