from odoo import models
from odoo.tools import format_datetime


class AccountMove(models.Model):
    _inherit = 'account.move'

    def _saud_hs_issue_time_riyadh(self):
        self.ensure_one()
        if not self.l10n_sa_confirmation_datetime:
            return ''
        return format_datetime(
            self.env,
            self.l10n_sa_confirmation_datetime,
            tz='Asia/Riyadh',
            dt_format='HH:mm:ss',
        )

    def _saud_hs_original_move(self):
        self.ensure_one()
        return self.reversed_entry_id or self.debit_origin_id

    def _saud_hs_special_tax_labels(self):
        """Taxes that are not the standard 15% rate need a treatment note."""
        self.ensure_one()
        labels = []
        taxes = self.invoice_line_ids.filtered(lambda line: line.display_type == 'product').tax_ids
        for tax in taxes:
            if tax.amount_type == 'percent' and abs(tax.amount - 15.0) < 0.001:
                continue
            label = tax.tax_label or tax.name
            if label and label not in labels:
                labels.append(label)
        return labels


class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    def _saud_hs_discount_amount(self):
        self.ensure_one()
        if not self.discount:
            return 0.0
        amount = self.price_unit * self.quantity * self.discount / 100.0
        return self.currency_id.round(amount) if self.currency_id else amount
