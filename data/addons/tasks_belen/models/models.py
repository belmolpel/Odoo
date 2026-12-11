from odoo import models, fields


class Task(models.Model):
    _name = 'tasks_belen.task'
    _description = 'Tarea de un proyecto'

    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")

    start_date = fields.Date (
        string = "Fecha de inicio",
        required = True,
        help = "Introduce aquí la fecha de inicio de la tarea"
    )

    end_date = fields.Date (
        string = "Fecha de fin",
        help = "Fecha y hora de finalización de la tarea"
    )

    is_done = fields.Boolean (
        string = "Finalizado",
        help = "Marca si está finalizada la tarea"
    )

    priority = fields.Selection (
        selection=[
            ('low', 'Baja'),
            ('medium', 'Media'),
            ('high', 'Alta'),
        ],
        string="Prioridad",
        help="Prioridad de la tarea"
    )
    help = "Selecciona prioridad"

    sprint_id = fields.Many2one(
        'tasks_belen.sprint',
        string="Sprint",
        ondelete='set null',
        help="Sprint al que pertenece esta tarea")


    technology_ids = fields.Many2many(
    'tasks_belen.technology',
    string="Tecnologías",
    help="Tecnologías que se usan en esta tarea")



class Sprint(models.Model):
    _name = 'tasks_belen.sprint'
    _description = 'Sprints del proyecto'

    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")

    start_date = fields.Date (
        string = "Fecha de inicio",
        required = True,
        help = "Introduce aquí la fecha de inicio del sprint"
    )

    end_date = fields.Date (
        string = "Fecha de fin",
        help = "Fecha y hora de finalización del sprint"
    )

    task_ids = fields.One2many(
    'tasks_belen.task',
    'sprint_id',
    string="Tareas del sprint"
    )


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