# from odoo import http


# class KitchenBelen(http.Controller):
#     @http.route('/kitchen_belen/kitchen_belen', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/kitchen_belen/kitchen_belen/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('kitchen_belen.listing', {
#             'root': '/kitchen_belen/kitchen_belen',
#             'objects': http.request.env['kitchen_belen.kitchen_belen'].search([]),
#         })

#     @http.route('/kitchen_belen/kitchen_belen/objects/<model("kitchen_belen.kitchen_belen"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('kitchen_belen.object', {
#             'object': obj
#         })

