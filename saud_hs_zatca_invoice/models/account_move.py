from odoo import api, fields, models
from odoo.exceptions import ValidationError
from odoo.tools import format_datetime


class AccountMove(models.Model):
    _inherit = 'account.move'

    saud_hs_deduction = fields.Monetary(
        string='Deduction',
        currency_field='currency_id',
        copy=False,
        help='Subtracted after VAT. The taxable amount and the VAT stay the same. '
             'The invoice gross total becomes the previous total minus this amount.',
    )
    saud_hs_deduction_note = fields.Char(
        string='Deduction Note',
        copy=False,
    )
    saud_hs_net_payable = fields.Monetary(
        string='Net Amount Due',
        currency_field='currency_id',
        compute='_compute_saud_hs_net_payable',
    )

    @api.depends('amount_total', 'saud_hs_deduction', 'currency_id')
    def _compute_saud_hs_net_payable(self):
        for move in self:
            net = move.amount_total - move.saud_hs_deduction
            move.saud_hs_net_payable = move.currency_id.round(net) if move.currency_id else net

    @api.depends_context('lang')
    @api.depends(
        'invoice_line_ids.currency_rate',
        'invoice_line_ids.tax_base_amount',
        'invoice_line_ids.tax_line_id',
        'invoice_line_ids.price_total',
        'invoice_line_ids.price_subtotal',
        'invoice_payment_term_id',
        'partner_id',
        'currency_id',
        'saud_hs_deduction',
    )
    def _compute_tax_totals(self):
        super()._compute_tax_totals()
        for move in self:
            totals = move.tax_totals
            if not totals or not move.saud_hs_deduction:
                continue
            if move.country_code != 'SA' or move.move_type not in ('out_invoice', 'out_refund'):
                continue
            totals = dict(totals)
            currency = move.currency_id
            gross = totals.get('total_amount_currency', 0.0) - move.saud_hs_deduction
            totals['saud_hs_deduction'] = move.saud_hs_deduction
            totals['saud_hs_gross_total'] = currency.round(gross) if currency else gross
            move.tax_totals = totals

    @api.constrains('saud_hs_deduction', 'amount_total')
    def _check_saud_hs_deduction(self):
        for move in self:
            if move.currency_id and move.currency_id.compare_amounts(move.saud_hs_deduction, 0.0) < 0:
                raise ValidationError('The deduction cannot be negative.')
            if move.is_invoice(include_receipts=True) and move.currency_id and move.currency_id.compare_amounts(move.saud_hs_deduction, move.amount_total) > 0:
                raise ValidationError('The deduction cannot be greater than the invoice total.')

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
