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
from odoo import models, fields, api


class OmniaDdtAccountIvoice(models.Model):
    _inherit = 'account.move'
    is_accompagnatoria = fields.Boolean("Is Accompagnatoria")
    carrier_id = fields.Many2one("res.partner", string="Carrier")
    delivery_address_id = fields.Many2one('res.partner', string='Delivery address')
    # Formatted address string built by onchange_delivery_address() below.
    # Was dropped from the model at some point after the 10.0->14.0 DB
    # migration (migrations/10.0.1.4/pre-migrate.py still assumes this
    # column exists) even though the view and onchange code kept using it -
    # redeclaring it here so both actually work.
    delivery_address = fields.Char(string='Delivery address (text)')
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
    peso_lordo = fields.Float('Peso Lordo')
    peso_netto = fields.Float('Peso Netto')
    unita_misura_peso = fields.Many2one('uom.uom', string="Unita' di misura")
    volume = fields.Char('Volume', size=64)
    number_of_packages = fields.Integer(string='Number of Packages', copy=False)
    notes_invoice = fields.Char(string='Annotazioni')
    weight_validity_message = fields.Html(compute='_compute_weight_validity')

    @api.depends('peso_lordo', 'peso_netto')
    @api.onchange('peso_lordo', 'peso_netto')
    def _compute_weight_validity(self):
        for invoice in self:
            msg = ''
            if len('%.2f' % invoice.peso_lordo) > 7:
                msg += 'Accompagnatoria gross weight cannot be exported in e-invoice because limit is 7 carachters<br>'
            if len('%.2f' % invoice.peso_netto) > 7:
                msg += 'Accompagnatoria net weight cannot be exported in e-invoice because limit is 7 carachters<br>'
            if msg:
                msg = '<div style="background-color:#ffaa00;">%s</div>' % (msg)
            invoice.weight_validity_message = msg

    @api.onchange('partner_id')
    def onchange_partner(self):
        for invoice in self:
            final_address = False
            if invoice.partner_id:
                for child in invoice.partner_id.child_ids:
                    if child.type == 'delivery':
                        final_address = child.id
            invoice.delivery_address_id = final_address
    
    @api.onchange('delivery_address_id')
    def onchange_delivery_address(self):
        for invoice in self:
            if invoice.delivery_address_id:
                invoice.delivery_address = ''
                if invoice.delivery_address_id.street:
                    invoice.delivery_address += ' ' + invoice.delivery_address_id.street
                if invoice.delivery_address_id.city:
                    invoice.delivery_address += ' ' + invoice.delivery_address_id.city
                if invoice.delivery_address_id.zip:
                    invoice.delivery_address += ' ' + invoice.delivery_address_id.zip
                if invoice.delivery_address_id.state_id:
                    invoice.delivery_address += ' ' + invoice.delivery_address_id.state_id.name
                if invoice.delivery_address_id.country_id:
                    invoice.delivery_address += ' ' + invoice.delivery_address_id.country_id.name
            else:
                return    
