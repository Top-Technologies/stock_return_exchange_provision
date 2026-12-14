# -*- coding: utf-8 -*-
from odoo import models


class StockMove(models.Model):
    _inherit = 'stock.move'

    def _get_src_account(self, accounts_data):
        self.ensure_one()
        provision_account = self.product_id.categ_id.property_stock_provision_account_id
        if (
            self.picking_id
            and self.picking_id.is_exchange_delivery
            and self.location_id.usage == 'customer'
            and provision_account
        ):
            return provision_account.id
        return super()._get_src_account(accounts_data)

    def _get_dest_account(self, accounts_data):
        self.ensure_one()
        provision_account = self.product_id.categ_id.property_stock_provision_account_id
        if (
            self.picking_id
            and self.picking_id.is_exchange_delivery
            and self.location_dest_id.usage == 'customer'
            and provision_account
        ):
            return provision_account.id
        return super()._get_dest_account(accounts_data)
