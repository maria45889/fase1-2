from odoo import models, fields, api
from datetime import date

class HistoriaClinica(models.Model):
    _name = 'hospital.historia_clinica'
    _description = 'Historia Clínica'

    partner_id = fields.Many2one(
        'res.partner',
        string="Paciente",
        required=True
    )

    name = fields.Char(compute="_compute_name", store=True)

    fecha_apertura = fields.Date(default=fields.Date.today, required=True)
    fecha_nacimiento = fields.Date(related='partner_id.fecha_nacimiento', store=True)
    edad = fields.Integer(related='partner_id.edad', store=True)

    diagnostico = fields.Text(string="Diagnóstico")
    plan_tratamiento = fields.Text(string="Plan de tratamiento")

    @api.depends('partner_id')
    def _compute_name(self):
        for rec in self:
            rec.name = rec.partner_id.name
