# from odoo import models, fields, api


# class kitchen_belen(models.Model):
#     _name = 'kitchen_belen.kitchen_belen'
#     _description = 'kitchen_belen.kitchen_belen'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

from odoo import models, fields


class Dish(models.Model):
    _name = 'kitchen_belen.dish'
    _description = 'Plato de la carta'

    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")