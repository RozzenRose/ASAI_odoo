from odoo import models, fields
from datetime import datetime


class ManufacturingDetail(models.Model):
    _name = 'manufacturing.detail'
    _description = 'Detail for Manufacturing'

    name = fields.Char(string='Detail Nameke', required=True)
    status = fields.Selection([
        ('ready', 'Готово к работе'),
        ('in_progress', 'В работе'),
        ('done', 'Готово'),
        ('reject', 'Брак')
    ], string='Status', default='ready')

    start_time = fields.Datetime(string='Start Time')
    end_time = fields.Datetime(string='End Time')

    def action_take(self):
        for rec in self:
            rec.status = 'in_progress'
            rec.start_time = datetime.now()

    def action_done(self):
        for rec in self:
            rec.status = 'done'
            rec.end_time = datetime.now()

    def action_reject(self):
        for rec in self:
            rec.status = 'reject'
            rec.end_time = datetime.now()
