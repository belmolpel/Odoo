from odoo import models, fields, api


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

    # código 
    code = fields.Char(
        string="Código",
        compute="_compute_code",
        help="Código generado automáticamente a partir del plato")

    
    price_with_vat = fields.Float(
        string="Precio con IVA",
        compute="_compute_price_with_vat",
        help="Código generado automáticamente a partir del IVA"
    )


    discount = fields.Float (
        string = "Descuento (%)",
        help = "Descuento aplicado al plato"
    )


    
    final_price = fields.Float(
        string="Precio final",
        store=True,
        compute="_compute_final_price",
        help="Código generado automáticamente a partir del precio final"
    )

    
     #---------------------------- campos computados --------------------------------

    @api.depends('category_id.name')
    def _compute_code(self):
        for dish in self:
            if not dish._origin.id:
                dish.code = False
            elif not dish.category_id:
                dish.code = "PLT_" + str(dish._origin.id)
            else:
                dish.code = dish.category_id.name[:3].upper() + "_" + str(dish._origin.id)


    @api.depends('price')
    def _compute_price_with_vat(self):
        for dish in self:
            dish.price_with_vat = dish.price * 1.10




    @api.depends('price', 'discount')
    def _compute_final_price(self):
        for dish in self:
            dish.final_price = dish.price * (1 - dish.discount / 100.0)

    #--------------------------------------------------------------------------------
