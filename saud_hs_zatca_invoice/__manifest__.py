{
    'name': 'Saud HS ZATCA Invoice',
    'version': '19.0.1.0.0',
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
    ],
    'post_init_hook': 'post_init_hook',
    'installable': True,
    'application': False,
}
