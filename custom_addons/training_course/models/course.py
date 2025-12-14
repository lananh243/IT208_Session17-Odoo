from odoo import models, fields

class Course(models.Model):
    _name= 'training.course'
    _description = 'Tạo Model Đơn Giản Với ORM của đào tạo khóa học'
    
    name = fields.Char(string='Tên', required=True)
    duration = fields.Integer(string='Thời lượng')
    active = fields.Boolean(string='Hoạt động', default=True)