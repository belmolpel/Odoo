from odoo import models, fields, api
from odoo.exceptions import ValidationError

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
        default=fields.Date.context_today,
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


    total_price = fields.Float(
    string="Precio total",
    compute="_compute_total_price",
    store=True
    )


    user_id = fields.Many2one(
        'res.users',
        string="Responsable",
        default=lambda self: self.env.user,
        help="Persona responsable de la tarea")


     #---------------------------- campos computados --------------------------------

    @api.depends('dish_ids.final_price')
    def _compute_total_price(self):
        for menu in self:
            menu.total_price = sum(menu.dish_ids.mapped('final_price'))

     #------------------------------ validaciones -------------------------------------

    @api.constrains('start_date', 'end_date')
    def _check_menu_dates(self):
        for menu in self:
            if menu.end_date and menu.end_date < menu.start_date:
                raise ValidationError(
                    "La fecha de fin del menú no puede ser anterior a la de inicio.")


    @api.constrains('is_active', 'dish_ids')
    def _check_menu_dishes(self):
        for menu in self:
            if menu.is_active and not menu.dish_ids:
                raise ValidationError(
                    "El menú debe de tener algún plato si está activo.")


