# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo.http import request

from odoo.addons.sign_oca.controllers.main import PortalSign


class PortalSignFixes(PortalSign):
    """The list labels are Python strings: only the module that writes them can
    translate them, so they are written again here."""

    def _get_my_sign_requests_searchbar_filters(self):
        filters = super()._get_my_sign_requests_searchbar_filters()
        labels = {
            "all": request.env._("All"),
            "sent": request.env._("sent"),
            "signed": request.env._("Signed"),
        }
        for key, label in labels.items():
            if key in filters:
                filters[key]["label"] = label
        return filters

    def _prepare_sign_portal_rendering_values(
        self, page=1, sign_page=False, **kwargs
    ):
        values = super()._prepare_sign_portal_rendering_values(
            page=page, sign_page=sign_page, **kwargs
        )
        labels = {
            "state": request.env._("Sent to Signed"),
            "reverse_state": request.env._("Signed to Sent"),
            "date": request.env._("Newest"),
            "reverse_date": request.env._("Oldest"),
        }
        for key, label in labels.items():
            if key in values["searchbar_sortings"]:
                values["searchbar_sortings"][key]["label"] = label
        return values
