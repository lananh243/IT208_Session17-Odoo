from odoo import models, fields

class Product(models.Model):
    _name= 'inventory.product'
    _description = 'Ánh Xạ ORM Với Model Product Catalog'

    name = fields.Char(string="Tên sản phẩm", required=True)
    price = fields.Float(string="Giá sản phẩm", default=0.0)
    stock = fields.Integer(string="Sản phẩm tồn kho")
    