# -*- coding: utf-8 -*-

from odoo import models, fields

class Carpooling(models.Model):
    _name = 'carpooling.carpooling'
    _description = """ this a model for carpooling """

    name = fields.Char(string="Name")
    taken_seats = fields.Integer(string="Taken Seats")
    departure_time = fields.Float(string="Departure time")
    departure_date = fields.Date(string="Departure date")
    note = fields.Text('Note')
    is_free = fields.Boolean('Est disponible')
    states = [('new', "New"),
                           ('available', "Has seats available"),
                           ('full', "Full")]
    state = fields.Selection(selection=states, default='new')

    def increment_departure_time(self):   # fonction pour pouvoir ajouter une heure de plus
        for rec in self:
            rec.departure_time += 1