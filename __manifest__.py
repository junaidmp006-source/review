# -*- coding: utf-8 -*-
{
    'name': 'import lines',
    'version': '19.0.1.0.0',
    'category': 'sale',
    'sequence': 1,
    'summary': 'import sale order lines',
    'depends': ['base','sale','product'],

    'data': [
        'security/ir.model.access.csv',
        'wizard/upload_file_wizard_views.xml',
        'views/sale_order_views.xml',

    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}