import logging

from odoo import models, fields, api
from odoo.exceptions import ValidationError

_logger = logging.getLogger(__name__)

class Dish(models.Model):
    _name = 'kitchen_belen.dish'
    _description = 'Plato de la carta'

    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")

    _name_unique = models.Constraint(
        'UNIQUE(name)',
        "Ya existe un plato con ese nombre.")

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



    def _default_category(self):
        category = self.env['kitchen_belen.category'].search([('name', '=', 'Sin clasificar')],
            order='category_id', limit=1)
        if not category:
            _logger.warning("No se encuentra una categoría.")
        return category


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



    #--------------------------- validaciones --------------------------------------


    @api.constrains('price')
    def _check_price(self):
        for dish in self:
            if dish.price < 0:
                raise ValidationError(
                    "El precio debe de ser mayor que 0")



    @api.constrains('preparation_time')
    def _check_preparation_time(self):
        for dish in self:
            if dish.preparation_time and not 1 <= dish.preparation_time <= 240:
                raise ValidationError(
                    "El tiempo de de preparación debe estar entre 1 y 240 minutos.")


    @api.constrains('discount')
    def _check_discount(self):
        for dish in self:
            if dish.discount and not 0 <= dish.discount <= 100:
                raise ValidationError(
                    "El descuento debe estar entre 0 y 100.")