from odoo import fields, models


class ProductTemplate(models.Model):
    _inherit = "product.template"

    x_storage_code = fields.Char(string="Code d'emplacement")
    x_fragile = fields.Boolean(string="Fragile")