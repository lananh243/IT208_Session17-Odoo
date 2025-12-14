from odoo import models, fields

class Book(models.Model):
    _name= 'library.book'
    _description = 'Áp Dụng Attributes Trong Model Book Library'

    title = fields.Char(string="Tiêu đề", required=True)
    pages = fields.Integer(string="Số trang", default=100)
    summary = fields.Text(string="Tóm tắt", copy=False)