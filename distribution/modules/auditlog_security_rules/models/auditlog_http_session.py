# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
import hashlib

from odoo import api, models
from odoo.http import request

PREFIX = "sha256:"


class AuditlogHTTPSession(models.Model):
    """A session identifier is enough to take over the session: keep a digest."""

    _inherit = "auditlog.http.session"

    @api.model
    def _session_digest(self, identifier):
        if identifier.startswith(PREFIX):
            return identifier
        return PREFIX + hashlib.sha256(identifier.encode()).hexdigest()

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("name"):
                vals["name"] = self._session_digest(vals["name"])
        return super().create(vals_list)

    @api.model
    def current_http_session(self):
        if not request or not request.session:
            return False
        digest = self._session_digest(request.session.sid)
        uid = request.env.uid
        session = self.search([("name", "=", digest), ("user_id", "=", uid)], limit=1)
        return (session or self.create({"name": digest, "user_id": uid})).id
