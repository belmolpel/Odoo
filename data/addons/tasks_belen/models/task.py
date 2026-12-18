import logging

from odoo import models, fields, api
from datetime import timedelta
from odoo.exceptions import ValidationError

_logger = logging.getLogger(__name__)

class Task(models.Model):
    _name = 'tasks_belen.task'
    _description = 'Tarea de un proyecto'

    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")

    start_date = fields.Date (
        string = "Fecha de inicio",
        required = True,
        default=fields.Datetime.now,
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
        default='medium',
        help="Prioridad de la tarea"
    )
    help = "Selecciona prioridad"



    def _default_sprint(self):
        sprint = self.env['tasks_belen.sprint'].search(
            [('start_date', '<=', fields.Datetime.now()),
             ('end_date', '>=', fields.Datetime.now())],
            order='start_date', limit=1)
        if not sprint:
            _logger.warning("No hay ningún sprint en curso: la tarea se crea sin sprint")
        return sprint


    sprint_id = fields.Many2one(
        'tasks_belen.sprint',
        string="Sprint",
        ondelete='set null',
        default=_default_sprint,
        help="Sprint al que pertenece esta tarea")


    technology_ids = fields.Many2many(
        'tasks_belen.technology',
        string="Tecnologías",
        help="Tecnologías que se usan en esta tarea")


    
    code = fields.Char(
        string="Código",
        compute="_compute_code",
        help="Código generado automáticamente a partir del sprint")


    user_id = fields.Many2one(
        'res.users',
        string="Responsable",
        default=lambda self: self.env.user,
        help="Persona responsable de la tarea")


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


    #-------------------------------- validaciones -----------------------------------


    @api.constrains('start_date', 'end_date')
    def _check_dates(self):
        for task in self:
            if task.end_date and task.end_date < task.start_date:
                raise ValidationError(
                    "La fecha de fin de la tarea no puede ser anterior a la de inicio.")




