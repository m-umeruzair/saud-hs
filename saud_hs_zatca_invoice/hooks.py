def post_init_hook(env):
    """Arabic must be active so the invoice can print both languages."""
    env['res.lang']._activate_lang('ar_001')
    # country_id on the company is not stored in Odoo 19; the partner country is.
    companies = env['res.company'].search([('partner_id.country_id.code', '=', 'SA')])
    if companies:
        companies.write({'l10n_gcc_dual_language_invoice': True})
