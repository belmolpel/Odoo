from odoo import models, fields


class Category(models.Model):
    _name = 'kitchen_belen.category'
    _description = 'Categoría'

    name = fields.Char(
        string="Nombre",
        required = True
    )

    description = fields.Text(
        string="Descripción"
    )

    # one2many amb Dish
    dish_ids = fields.One2many(
        'kitchen_belen.dish',
        'category_id',
        string = "Platos de la categoría"
    )

