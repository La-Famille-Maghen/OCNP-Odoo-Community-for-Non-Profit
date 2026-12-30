# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import http
from odoo.exceptions import ValidationError
from odoo.http import request

from odoo.addons.website_payment.controllers.portal import PaymentPortal


class DonationDesignationPortal(PaymentPortal):
    @http.route()
    def donation_transaction(
        self,
        amount,
        currency_id,
        partner_id,
        access_token,
        minimum_amount=0,
        **kwargs,
    ):
        designation_id = self._cast_as_int(kwargs.pop("donation_designation_id", None))
        if designation_id:
            designations = request.env[
                "account.analytic.account"
            ]._get_donation_designations(request.website.company_id)
            if designation_id not in designations.ids:
                raise ValidationError(
                    request.env._("This donation designation is not available.")
                )
            # The core hands nothing of ours down to _create_transaction.
            request.donation_designation_id = designation_id
        return super().donation_transaction(
            amount,
            currency_id,
            partner_id,
            access_token,
            minimum_amount=minimum_amount,
            **kwargs,
        )

    def _create_transaction(self, *args, custom_create_values=None, **kwargs):
        designation_id = getattr(request, "donation_designation_id", None)
        if designation_id:
            custom_create_values = dict(
                custom_create_values or {}, donation_designation_id=designation_id
            )
        return super()._create_transaction(
            *args, custom_create_values=custom_create_values, **kwargs
        )

    def _get_extra_payment_form_values(self, is_donation=False, **kwargs):
        rendering_context = super()._get_extra_payment_form_values(
            is_donation=is_donation, **kwargs
        )
        if is_donation:
            designations = request.env[
                "account.analytic.account"
            ]._get_donation_designations(request.website.company_id)
            # Preselected by a link (?donation_designation_id=) or by the
            # data-donation-designation attribute of a donation button.
            options = rendering_context.get("donation_options") or {}
            asked = self._cast_as_int(
                kwargs.get("donation_designation_id")
                or options.get("donationDesignation")
            )
            rendering_context.update(
                donation_designations=designations,
                donation_designation_id=asked if asked in designations.ids else False,
            )
        return rendering_context
