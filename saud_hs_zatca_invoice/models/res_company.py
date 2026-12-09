from odoo import api, models


class ResCompany(models.Model):
    _inherit = 'res.company'

    @api.model_create_multi
    def create(self, vals_list):
        companies = super().create(vals_list)
        saud_companies = companies.filtered(
            lambda company: company.country_id.code == 'SA' and not company.l10n_gcc_dual_language_invoice
        )
        if saud_companies:
            saud_companies.write({'l10n_gcc_dual_language_invoice': True})
        return companies
