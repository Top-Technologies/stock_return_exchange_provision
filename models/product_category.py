# -*- coding: utf-8 -*-
from odoo import fields, models


class ProductCategory(models.Model):
    _inherit = 'product.category'

    property_stock_provision_account_id = fields.Many2one(
        'account.account',
        string='Provision Account',
        company_dependent=True,
        check_company=True,
        domain="[('deprecated', '=', False)]",
        help="When delivering products via Return for Exchange, this account will be "
             "debited instead of the default Stock Output / Cost account. Leave empty "
             "to use standard Odoo accounting.",
    )
