# from odoo import models, fields, api


# class tasks_belen(models.Model):
#     _name = 'tasks_belen.tasks_belen'
#     _description = 'tasks_belen.tasks_belen'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

from odoo import models, fields


class Task(models.Model):
    _name = 'tasks_belen.task'
    _description = 'Tarea de un proyecto'

    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")

