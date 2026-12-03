# -*- coding: utf-8 -*-
##############################################################################
#
#    OmniaSolutions, ERP-PLM-CAD Open Source Solutions
#    Copyright (C) 2011-2024 https://OmniaSolutions.website
#
#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU Affero General Public License as
#    published by the Free Software Foundation, either version 3 of the
#    License, or (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU Affero General Public License for more details.
#
#    You should have received a copy of the GNU Affero General Public License
#    along with this prograIf not, see <http://www.gnu.org/licenses/>.
#
##############################################################################
from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    proforma_number = fields.Char("ProForma Number",
                                  help="""
                                  Assing a pro forma number to the sale order
                                  """)
    
    def assign_pro_forma_number(self):
        for sale_order in self:
            sale_order.proforma_number = self.env['ir.sequence'].next_by_code('pro.forma.number')
