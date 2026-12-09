{
    'name': 'Saud HS ZATCA Invoice',
    'version': '19.0.1.3.0',
    'category': 'Accounting/Localizations',
    'summary': 'Bilingual ZATCA invoice PDF on the standard Bubble layout',
    'description': """
Customer invoice PDF for Saudi Arabia on Odoo's Bubble document layout.

Arabic is printed beside the English labels (unit price, quantity, VAT,
subtotal, totals). The PDF also shows the seller VAT and commercial
registration, buyer VAT, issue time, line discount amount, and the
Phase 1 ZATCA QR code from Saudi localization.
    """,
    'author': 'saud-hs',
    'license': 'LGPL-3',
    'depends': ['l10n_sa'],
    'data': [
        'views/report_invoice.xml',
        'views/account_move_views.xml',
    ],
    'post_init_hook': 'post_init_hook',
    'assets': {
        'web.assets_backend': [
            'saud_hs_zatca_invoice/static/src/components/tax_totals.xml',
        ],
        'web.report_assets_common': [
            'saud_hs_zatca_invoice/static/src/scss/invoice_report.scss',
        ],
    },
    'installable': True,
    'application': False,
}
