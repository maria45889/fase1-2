{
    'name': 'Historia Clínica',
    'version': '1.0.0',
    'category': 'Healthcare',
    'summary': 'Gestión de historias clínicas',
    'description': 'Módulo para el registro y gestión de historias clínicas de pacientes.',
    'author': 'Maria Jose Taco',
    'license': 'LGPL-3',
    'depends': [
        'base',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/res_partner_view.xml',
        'views/historia_clinica_view.xml',
        'report/antecedente_familiar_report.xml',
        'report/historia_clinica_report.xml',
    ],
    'installable': True,
    'application': True,
}
