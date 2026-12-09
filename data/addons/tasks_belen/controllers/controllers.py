# from odoo import http


# class TasksBelen(http.Controller):
#     @http.route('/tasks_belen/tasks_belen', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/tasks_belen/tasks_belen/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('tasks_belen.listing', {
#             'root': '/tasks_belen/tasks_belen',
#             'objects': http.request.env['tasks_belen.tasks_belen'].search([]),
#         })

#     @http.route('/tasks_belen/tasks_belen/objects/<model("tasks_belen.tasks_belen"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('tasks_belen.object', {
#             'object': obj
#         })

