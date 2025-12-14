from odoo import models, fields

class Student(models.Model):
    _name= 'school.student'
    _description = 'Quản lý sinh viên'

    name = fields.Char(string="Tên sinh viên", required=True)
    age = fields.Integer(string="Tuổi sinh viên")
    bio = fields.Text(string="Tiểu sử")
    is_active = fields.Boolean(string="Trạng thái hoạt động", default=True)