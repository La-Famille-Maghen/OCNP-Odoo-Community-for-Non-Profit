# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import http
from odoo.exceptions import ValidationError
from odoo.http import request

from odoo.addons.website_payment.controllers.portal import PaymentPortal

ADDRESS = ("street", "zip", "city")


class DonationReceiptPortal(PaymentPortal):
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
        typed = kwargs.pop("donation_receipt_address", None)
        if typed is not None:
            address = {name: str(typed.get(name) or "").strip() for name in ADDRESS}
            if not all(address.values()):
                raise ValidationError(
                    request.env._("A tax receipt needs your street, zip code and city.")
                )
            # The core hands nothing of ours down to _create_transaction.
            request.donation_receipt_address = address
        return super().donation_transaction(
            amount,
            currency_id,
            partner_id,
            access_token,
            minimum_amount=minimum_amount,
            **kwargs,
        )

    def _create_transaction(self, *args, **kwargs):
        transaction = super()._create_transaction(*args, **kwargs)
        address = getattr(request, "donation_receipt_address", None)
        if address:
            # After the creation, which copies the address of the partner.
            transaction.write(
                {
                    "donation_receipt_requested": True,
                    "partner_address": address["street"],
                    "partner_zip": address["zip"],
                    "partner_city": address["city"],
                }
            )
        return transaction

    def _get_extra_payment_form_values(self, is_donation=False, **kwargs):
        rendering_context = super()._get_extra_payment_form_values(
            is_donation=is_donation, **kwargs
        )
        if is_donation:
            user = request.env.user
            partner = None if user._is_public() else user.partner_id
            rendering_context["donation_receipt_address"] = {
                name: partner[name] if partner else "" for name in ADDRESS
            }
        return rendering_context
