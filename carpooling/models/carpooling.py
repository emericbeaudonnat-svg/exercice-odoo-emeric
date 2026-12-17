# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError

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
    company_currency = fields.Many2one('res.currency', string="Currency", compute="_compute_company_currency")
    amount_per_km = fields.Monetary(string="Amount per km", currency_field="company_currency")
    resume = fields.Html(string="Resume")
    image = fields.Binary(string="Image")
    car_id = fields.Many2one('car.car', string="Car")
    brand = fields.Char(string="Marque", related="car_id.brand", readonly=False)
    tag_ids = fields.Many2many('tag.tag', string="Tags")
    km = fields.Float(string="KM")

    cost = fields.Monetary(string="Cost", currency_field="company_currency", compute="_compute_cost")

    @api.onechange('car_id')
    def onchange_car_id(self):
        cars = self.env['car.car'].search([])
        print(cars)
        for car in cars:
            print(car.name)

    @api.depends('km')
    def _check_km(self):
        for rec in self:
            if rec.km < 0:
                raise ValidationError('You cannot add negative km')

    @api.depends('km', 'amount_per_km')
    def _compute_cost(self):
        for rec in self:
            rec.cost = rec.amount_per_km * rec.km

    def _compute_company_currency(self):
        for rec in self:
            rec.company_currency = self.env.company.currency_id.id

    def increment_departure_time(self):   # fonction pour pouvoir ajouter une heure de plus
        for rec in self:
            rec.departure_time += 1