from dataclasses import fields
from datetime import timedelta

def action_start(self):
    for order in self:
        order.state = 'in_progress'
def action_done(self):
    for order in self:
        order.state = 'done'
        order.date_close = fields.Datetime.now()
def action_cancel(self):
    for order in self:
        order.state = 'cancel'
def _cron_auto_close_old_orders(self, days=7):
    limit_date = fields.Datetime.now() - timedelta(days=days)
    orders = self.search([
        ('state', '=', 'in_progress'),
        ('date_open', '<=', limit_date),
    ])
    for order in orders:
        order.state = 'done'
        order.date_close = fields.Datetime.now()

state = fields.Selection(
    [
        ('draft', 'Borrador'),
        ('in_progress', 'En progreso'),
        ('done', 'Finalizada'),
        ('cancel', 'Cancelada'),
    ],
    default='draft'
)
