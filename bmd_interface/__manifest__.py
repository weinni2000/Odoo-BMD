# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
{
    'name': 'BMD-Export',
    'author': 'it-fact GmbH',
    'website': 'https://it-fact.com',
    'category': 'Accounting',
    'summary': 'Export von Daten für BMD',
    'application': True,
    'depends': ['base', 'account'],
    'data': [
        'wizard/bmd_export.xml',
        'security/ir.model.access.csv'
    ]
}
