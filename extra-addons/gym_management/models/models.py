from odoo import models, fields, api, exceptions

class GymMember(models.Model):
    _name = 'gym.member'
    _description = 'Socio del Gimnasio'

    name = fields.Char(string='Nombre', required=True)
    birthday = fields.Date(string='Fecha de Nacimiento')
    age = fields.Integer(string='Edad')
    weight = fields.Float(string='Peso (kg)')
    height = fields.Float(string='Altura (cm)')
    bmi = fields.Float(string='IMC', compute='_compute_bmi', store=True)
    trainer_id = fields.Many2one('gym.trainer', string='Entrenador')

    @api.depends('weight', 'height')
    def _compute_bmi(self):
        for record in self:
            if record.height > 0:
                height_m = record.height / 100
                record.bmi = record.weight / (height_m * height_m)
            else:
                record.bmi = 0
                 
                 
                 
                 
                 
                 
                 
                 
                 
                 
            @api.constrains('weight', 'height')
            def _check_values(self):
                for record in self:
                    if record.weight <= 0 or record.height <= 0:
                        raise exceptions.ValidationError('El peso y la altura deben ser mayores a cero,por  favor intente de nuevo')       
                 

class GymTrainer(models.Model):
    _name = 'gym.trainer'
    _description = 'Entrenador'

    name = fields.Char(string='Nombre', required=True)
    specialty = fields.Selection([
        ('musculacion', 'Musculación'),
        ('cardio', 'Cardio'),
        ('crossfit', 'Crossfit')
    ], string='Especialidad', default='musculacion')

class ResPartner(models.Model):
    _inherit = 'res.partner'

    is_gym_member = fields.Boolean(string='Es Socio del Gimnasio')
    gym_weight = fields.Float(string='Peso Gym (kg)')
    gym_height = fields.Float(string='Altura Gym (cm)')