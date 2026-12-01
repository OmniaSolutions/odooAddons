# -*- coding: utf-8 -*-
import logging

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    """Re-link every external picking to the production it was created for.

    getExtPickIds() used to search the workorder pickings by the production
    id, so a production whose id equals the id of a workorder of another
    production took that workorder's pickings, and the compute of
    external_pickings_count wrote them into external_production.
    sub_production_id always holds the production the picking was created
    for (workorder pickings included), so it is the reference.
    """
    cr.execute("""
        UPDATE stock_picking p
           SET external_production = p.sub_production_id
          FROM mrp_production m
         WHERE m.id = p.sub_production_id
           AND p.external_production IS DISTINCT FROM p.sub_production_id
    """)
    _logger.info("manufacturing_subcontracting_rule: %s external pickings re-linked to their production", cr.rowcount)
