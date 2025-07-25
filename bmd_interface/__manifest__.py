# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
{
    'name': 'BMD-Schnittstelle',
    'author': 'it-fact GmbH',
    'version': '18.0.1.2',
    'website': 'https://it-fact.com',
    'category': 'Accounting',
    'summary': 'Export von Daten für BMD',
    'application': True,
    'license': 'OPL-1',
    'depends': ['base', 'account'],
    'data': [
        'wizard/bmd_export.xml',
        'security/ir.model.access.csv'
    ],
    "images": ["images/connect.png"],
    "support": "o@it-fact.com",
    "maintainer": "it-fact GmbH",
    "post_init_hook": "post_init",
    "price": 2400.00,
    "currency": "EUR",
}
