# -*- coding: utf-8 -*-
# from odoo import http


# class UniversityCourse(http.Controller):
#     @http.route('/university_course/university_course', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/university_course/university_course/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('university_course.listing', {
#             'root': '/university_course/university_course',
#             'objects': http.request.env['university_course.university_course'].search([]),
#         })

#     @http.route('/university_course/university_course/objects/<model("university_course.university_course"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('university_course.object', {
#             'object': obj
#         })

