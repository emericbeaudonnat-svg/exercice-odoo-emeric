# -*- coding: utf-8 -*-

from odoo import models, fields

class Tag(models.Model):
    _name = 'tag.tag'
    _description = 'Tags de covoiturage'

    name = fields.Char(string="Nom", required=True)
    color = fields.Integer(string="Couleur")  # Optionnel, utile pour des tags colorés



