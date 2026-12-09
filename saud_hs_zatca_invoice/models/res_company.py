from odoo import api, models


class ResCompany(models.Model):
    _inherit = 'res.company'

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('l10n_gcc_dual_language_invoice'):
                continue
            country = self.env['res.country'].browse(vals.get('country_id'))
            if country.code == 'SA':
                vals['l10n_gcc_dual_language_invoice'] = True
        return super().create(vals_list)
