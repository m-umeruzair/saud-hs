def post_init_hook(env):
    """Arabic must be active so the invoice can print both languages."""
    env['res.lang']._activate_lang('ar_001')
    env['res.company'].search([('country_id.code', '=', 'SA')]).write({
        'l10n_gcc_dual_language_invoice': True,
    })
