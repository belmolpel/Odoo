from odoo import models, fields


class Dish(models.Model):
    _name = 'kitchen_belen.dish'
    _description = 'Plato de la carta'

    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")

    price = fields.Float (
        string = "Precio",
        required = True,
        help = "Introduce aquí el precio"
    )

    preparation_time = fields.Integer (
        string = "Tiempo de preparación",
        help = "Tiempo de preparación en minutos"
    )

    available = fields.Boolean (
        string = "Disponible",
        default = True,
        help = "Disponibilidad"
    )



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

    


