# -*- coding: utf-8 -*-
from odoo import models


class ReturnPicking(models.TransientModel):
    _inherit = 'stock.return.picking'

    def _create_exchange(self, return_picking):
        exchange_picking = super()._create_exchange(return_picking)
        if exchange_picking:
            exchange_picking.is_exchange_delivery = True
        return exchange_picking
