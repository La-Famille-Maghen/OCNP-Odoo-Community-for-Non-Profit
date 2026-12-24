# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).


def post_init_hook(env):
    """Give French companies without a reference paid time off type the standard one.

    l10n_fr_hr_holidays requires this field on the settings screen: as long as it is
    empty, no other setting can be saved. A choice already made is kept.
    """
    leave_type = env.ref(
        "hr_holidays.leave_type_paid_time_off", raise_if_not_found=False
    )
    if not leave_type or not leave_type.active:
        return
    companies = env["res.company"].search(
        [("l10n_fr_reference_leave_type", "=", False)]
    )
    companies.filtered(
        lambda company: company.country_id.code == "FR"
        and leave_type.company_id.id in (False, company.id)
    ).write({"l10n_fr_reference_leave_type": leave_type.id})
