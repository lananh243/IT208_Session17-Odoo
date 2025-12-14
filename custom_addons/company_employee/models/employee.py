from odoo import models, fields

class Employee(models.Model):
    _name= 'company.employee'
    _description = 'Model Employee Record Với Selection'

    name = fields.Char(required=True)

    position = fields.Selection(
        [
            ('staff', 'Staff'),
            ('leader', 'Leader'),
            ('manager', 'Manager'),
        ],
        default='staff'
    )

    is_active = fields.Boolean(default=True)
