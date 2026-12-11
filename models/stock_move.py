# -*- coding: utf-8 -*-
from odoo import models


class StockMove(models.Model):
    _inherit = 'stock.move'

    def _get_dest_account(self, accounts_data):
        if (
            self.picking_id
            and self.picking_id.is_exchange_delivery
            and self.location_dest_id.usage == 'customer'
            and self.product_id.categ_id.property_stock_provision_account_id
        ):
            return self.product_id.categ_id.property_stock_provision_account_id.id
        return super()._get_dest_account(accounts_data)
