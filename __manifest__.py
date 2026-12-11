# -*- coding: utf-8 -*-
{
    'name': 'Stock Return Exchange Provision Accounting',
    'version': '18.0.1.0.0',
    'category': 'Inventory/Accounting',
    'summary': 'Debit Provision Account instead of Cost/Output on Return for Exchange deliveries',
    'description': """
Adds a Provision Account field on Product Category.
When a customer returns items and a Return for Exchange delivery is validated,
if a Provision Account is configured on the product category, the journal entry
debits the Provision Account and credits the Inventory Valuation Account.
Otherwise, standard Odoo accounting is preserved.
    """,
    'author': 'DINA',
    'license': 'LGPL-3',
    'depends': ['stock_account'],
    'data': [
        'views/product_category_views.xml',
        'views/stock_picking_views.xml',
    ],
    'installable': True,
    'application': False,
}
