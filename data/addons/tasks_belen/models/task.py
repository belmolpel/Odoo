from odoo import models, fields, api
from datetime import timedelta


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


    
    code = fields.Char(
        string="Código",
        compute="_compute_code",
        help="Código generado automáticamente a partir del sprint")


    #---------------------------- campos computados --------------------------------

    @api.depends('sprint_id.name')
    def _compute_code(self):
        for task in self:
            if not task._origin.id:
                task.code = False
            elif not task.sprint_id:
                task.code = "TSK_" + str(task._origin.id)
            else:
                task.code = task.sprint_id.name.upper() + "_" + str(task._origin.id)


    #--------------------------------------------------------------------------------



