# saud-hs

Custom addons for Odoo 19. This repository holds only custom modules. Odoo itself is not included.

Add this directory to the server addons path, after the core addons directory:

```text
addons_path = /path/to/odoo/addons,/path/to/saud-hs
```

Each module is a folder in the repository root:

```text
saud-hs/
  my_module/
    __init__.py
    __manifest__.py
```

Use a module version that starts with the series, for example `19.0.1.0.0`.

## saud_hs_zatca_invoice

Customer invoice PDF for a Saudi company. The document layout stays Bubble (`external_layout_bubble`). Labels such as unit price, quantity, VAT, and subtotal are printed in Arabic and English.

Install `Saudi Arabia - Accounting` (`l10n_sa`) first, then this module. On the company, set the country to Saudi Arabia, fill the VAT number and the Company Registry (commercial registration), and keep the document layout on Bubble. The Phase 1 QR code is printed after the invoice is posted.
