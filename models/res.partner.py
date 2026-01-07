from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import date

class ResPartner(models.Model):
    _inherit = 'res.partner'

    cedula = fields.Char(
        string="Cédula",
        required=True,
        size=10
    )
    celular = fields.Char(
        string="Celular",
        size=10
    )
    fecha_nacimiento = fields.Date(string="Fecha de nacimiento")
    edad = fields.Integer(string="Edad", compute="_compute_edad", store=True)

    @api.depends('fecha_nacimiento')
    def _compute_edad(self):
        for rec in self:
            if rec.fecha_nacimiento:
                hoy = date.today()
                rec.edad = hoy.year - rec.fecha_nacimiento.year - (
                    (hoy.month, hoy.day) < (rec.fecha_nacimiento.month, rec.fecha_nacimiento.day)
                )
            else:
                rec.edad = 0

    @api.constrains('cedula')
    def _check_cedula(self):
        for rec in self:
            if rec.cedula:
                if not rec.cedula.isdigit():
                    raise ValidationError("❌ La cédula debe contener SOLO números.")
                if len(rec.cedula) != 10:
                    raise ValidationError("❌ La cédula debe tener EXACTAMENTE 10 dígitos.")

    @api.constrains('celular')
    def _check_celular(self):
        for rec in self:
            if rec.celular:
                if not rec.celular.isdigit():
                    raise ValidationError("❌ El número de celular debe contener SOLO números.")
                if len(rec.celular) != 10:
                    raise ValidationError("❌ El número de celular debe tener EXACTAMENTE 10 dígitos.")
