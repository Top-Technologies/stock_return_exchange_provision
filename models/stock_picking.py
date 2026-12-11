# -*- coding: utf-8 -*-
from odoo import fields, models


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    is_exchange_delivery = fields.Boolean(
        string='Is Exchange Delivery',
        copy=False,
        help='Technical field indicating this delivery was created via Return for Exchange.',
    )
