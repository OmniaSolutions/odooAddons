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
from odoo import models, fields, _


class SaleOrdet(models.Model):
    _inherit = 'sale.order'

    is_accompagnatoria = fields.Boolean("Is Accompagnatoria")
    # carrier_id not redeclared: 'delivery.carrier' already provides
    # sale.order.carrier_id natively in v20, no data loss.
    data_ritiro = fields.Datetime('Data e ora ritiro')
    data_consegna = fields.Datetime('Data e ora consegna')
    # Condizione di trasporto / descrizione merce / causale trasporto for the DDT.
    # Commented out, not removed: their OCA models are not available in v20 yet.
    # carriage_condition_id = fields.Many2one('stock.picking.carriage_condition', 'Carriage condition')
    # goods_description_id = fields.Many2one('stock.picking.goods_description', 'Description of goods')
    # transportation_reason_id = fields.Many2one('stock.picking.transportation_reason', 'Reason for transportation')
    ddt_reason = fields.Selection([('MITTENTE', 'Mittente'),
                                   ('DESTINATARIO', 'Destinatario'),
                                   ('VETTORE', 'Vettore'),
                                   ],
                                  'Trasporto a Cura di')
    peso_lordo = fields.Float(_('Peso Lordo'))
    peso_netto = fields.Float(_('Peso Netto'))
    unita_misura_peso = fields.Many2one('uom.uom', string="Unita' di misura")
    volume = fields.Char('Volume', size=64)
    number_of_packages = fields.Integer(string='Number of Packages', copy=False)
