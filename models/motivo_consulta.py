from odoo import models, fields

class MotivoConsulta(models.Model):
    _name = 'hc.motivo.consulta'
    _description = 'Motivo de Consulta'
    _order = 'name'

    name = fields.Char(string="Motivo", required=True)
    active = fields.Boolean(default=True)
