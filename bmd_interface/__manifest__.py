# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
{
    'name': 'BMD-Export',
    'author': 'it-fact GmbH',
    'version': '18.0.1.1',
    'website': 'https://it-fact.com',
    'category': 'Accounting',
    'summary': 'Export von Daten für BMD',
    'application': True,
    'license': 'OPL-1',
    'depends': ['base', 'account'],
    'data': [
        'wizard/bmd_export.xml',
        'security/ir.model.access.csv'
    ]
}
