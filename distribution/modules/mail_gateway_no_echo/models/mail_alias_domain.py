# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import api, models
from odoo.tools import email_split


class MailAliasDomain(models.Model):
    _inherit = "mail.alias.domain"

    @api.model
    def _get_own_domains(self):
        """Domains whose mail comes back to this database: the alias domains and
        the domains allowed for the catchall."""
        # Alias domains are restricted to administrators; only their names are used.
        # A configuration table: every row is needed.
        # pylint: disable-next=no-search-all
        domains = set(self.sudo().search([]).mapped("name"))
        allowed = (
            self.env["ir.config_parameter"]
            .sudo()
            .get_param("mail.catchall.domain.allowed")
        )
        domains.update((allowed or "").split(","))
        return {domain.strip().lower() for domain in domains if domain.strip()}

    @api.model
    def _is_own_notification_address(self, email):
        """Whether `email` is a technical address of this database: the address
        it sends from, or the one receiving its catchall or bounces, on any of
        its own domains. Mail from such an address is never a correspondent."""
        addresses = email_split(email or "")
        if not addresses:
            return False
        address = addresses[0].lower()
        local_part, _sep, domain = address.rpartition("@")
        technical = set()
        # A configuration table: every row is needed.
        # pylint: disable-next=no-search-all
        for alias_domain in self.sudo().search([]):
            if address == (alias_domain.default_from_email or "").lower():
                return True
            technical.update(
                (alias_domain.catchall_alias, alias_domain.bounce_alias)
                + tuple((alias_domain.default_from or "").split("@")[:1])
            )
        return (
            local_part in {name.lower() for name in technical if name}
            and domain in self._get_own_domains()
        )
