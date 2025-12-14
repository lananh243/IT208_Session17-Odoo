# -*- coding: utf-8 -*-
# from odoo import http


# class PaymentReport(http.Controller):
#     @http.route('/payment_report/payment_report', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/payment_report/payment_report/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('payment_report.listing', {
#             'root': '/payment_report/payment_report',
#             'objects': http.request.env['payment_report.payment_report'].search([]),
#         })

#     @http.route('/payment_report/payment_report/objects/<model("payment_report.payment_report"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('payment_report.object', {
#             'object': obj
#         })

