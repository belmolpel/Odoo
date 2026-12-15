from odoo import models, fields, api
from datetime import timedelta


class Technology(models.Model):
    _name = 'tasks_belen.technology'
    _description = 'Tecnología'

    name = fields.Char(
        string="Nombre",
        required=True,
        help="Nombre de la tecnología")

    description = fields.Text(
        string="Descripción",
        help="Breve descripción de la tecnología")

    image = fields.Image(
        string="Logo",
        max_width=256,
        max_height=256,
        help="Logo de la tecnología")

    task_ids = fields.Many2many(
    'tasks_belen.task',
    string="Tareas",
    help="Tareas en las que se usa esta tecnología")