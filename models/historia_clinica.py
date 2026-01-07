from odoo import models, fields, api

class HistoriaClinica(models.Model):
    _name = 'hospital.historia_clinica'
    _description = 'Historia Clínica'

    partner_id = fields.Many2one(
        'res.partner',
        string="Paciente",
        required=True
    )

    name = fields.Char(
        string="Historia Clínica",
        compute="_compute_name",
        store=True
    )

    cedula = fields.Char(related='partner_id.cedula', store=True, readonly=True)
    celular = fields.Char(related='partner_id.celular', store=True, readonly=True)
    edad = fields.Integer(related='partner_id.edad', store=True, readonly=True)

    fecha_apertura = fields.Date(
        string="Fecha de apertura",
        default=fields.Date.today,
        required=True
    )

    ocupacion = fields.Char(string="Ocupación")
    recomendado_por = fields.Char(string="Recomendado por")
    motivo_consulta = fields.Text(string="Motivo de la consulta")

    enfermedad_3_anos = fields.Boolean(string="Enfermedad últimos 3 años")
    hospitalizado_3_anos = fields.Boolean(string="Hospitalizado últimos 3 años")
    alergias = fields.Boolean(string="Alergias")
    intervencion_quirurgica = fields.Boolean(string="Intervención quirúrgica")

    antecedente_familiar_ids = fields.One2many(
        'hc.antecedente.familiar',
        'historia_clinica_id',
        string="Antecedentes Familiares"
    )

    diagnostico_plan = fields.Html(string="Diagnóstico y Plan")

    @api.depends('partner_id', 'partner_id.name')
    def _compute_name(self):
        for rec in self:
            rec.name = f"HC - {rec.partner_id.name}" if rec.partner_id else "Historia Clínica"
