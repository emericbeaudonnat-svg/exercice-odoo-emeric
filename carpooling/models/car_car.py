# -*- coding: utf-8 -*-

from odoo import models, fields, api

class Car(models.Model):
    _name = 'car.car'

    name = fields.Char(string="Marque")
    carpooling_ids = fields.One2many('carpooling.carpooling', 'car_id', string="Carpooling")
    brand = fields.Char(string="Marque")