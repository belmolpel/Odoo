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

    # many2one amb Category
    category_id = fields.Many2one(
        'kitchen_belen.category',
        string="Categoría",
        ondelete='set null',
        help="Categoría a la que pertenece este plato"
    )


    # relación many2many con Menu
    menu_ids = fields.Many2many(
    'kitchen_belen.menu',
    string="Menú",
    help="Menú con los platos")


    # relación many2many con Ingredient
    ingredient_ids = fields.Many2many(
    'kitchen_belen.ingredient',
    string="Ingrediente",
    help="Ingredientes de los platos")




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





class Menu(models.Model):
    _name = 'kitchen_belen.menu'
    _description = 'Menú'

    name = fields.Char(
        string="Nombre",
        required = True
    )

    description = fields.Text(
        string="Descripción"
    )

    menu_type = fields.Selection (
        selection=[
            ('daily', 'Diario'),
            ('weekend', 'Fin de semana'),
            ('tasting', 'Desgustación'),
        ],
        string = "Menú",
        help = "Menú"
    )

    start_date = fields.Date (
        string = "Fecha de inicio",
        required = True,
        help = "Introduce aquí la fecha de inicio"
    )

    end_date = fields.Date (
        string = "Fecha de fin",
        help = "Fecha y hora de finalización"
    )

    is_active = fields.Boolean (
        string = "Activado",
        help = "Marca si el menú está activo"
    )


    # relación many2many con Dish
    dish_ids = fields.Many2many(
    'kitchen_belen.dish',
    string="Platos",
    help="Platos en el menú")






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