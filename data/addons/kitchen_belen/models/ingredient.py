from odoo import models, fields

class Ingredient(models.Model):
    _name = 'kitchen_belen.ingredient'
    _description = 'Menú'
    _rec_name = 'name'

    name = fields.Char(
        string="Nombre",
        required = True
    )

    description = fields.Text(
        string="Descripción"
    )

    is_allergen = fields.Boolean (
        string = "Alergénico",
        help = "Indica si la comida es alergénica o no"
    )


    # relación many2many con Dish
    dish_ids = fields.Many2many(
    'kitchen_belen.dish',
    string="Plato",
    help="Platos con sus ingredientes")