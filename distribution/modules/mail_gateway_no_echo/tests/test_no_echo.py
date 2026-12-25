# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo.tests import TransactionCase, tagged


@tagged("-at_install", "post_install")
class TestNoEcho(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env["mail.alias.domain"].create(
            {"name": "ours.example.com", "default_from": "notifications"}
        )
        cls.env["ir.config_parameter"].sudo().set_param(
            "mail.catchall.domain.allowed", "ours.example.com,legacy.example.com"
        )
        cls.platform = cls.env["res.partner"].create(
            {"name": "Platform", "email": "contact@platform.example.org"}
        )
        cls.thread = cls.env["res.partner"].create({"name": "Thread"})

    def _platform_notifications(self, to, message_type="email"):
        message = self.thread.message_post(
            body="Good news!",
            subtype_xmlid="mail.mt_comment",
            message_type=message_type,
            partner_ids=self.platform.ids,
            incoming_email_to=to,
            message_id="<%s-%s@client.example.org>" % (message_type, self.thread.id),
        )
        return self.env["mail.notification"].search(
            [
                ("mail_message_id", "=", message.id),
                ("res_partner_id", "=", self.platform.id),
            ]
        )

    def test_reply_already_addressed_outside_is_not_copied(self):
        self.assertFalse(
            self._platform_notifications(
                "candidate@example.org,noreply@ours.example.com"
            )
        )

    def test_reply_to_our_address_only_still_reaches_the_correspondent(self):
        self.assertTrue(self._platform_notifications("noreply@ours.example.com"))

    def test_allowed_catchall_domain_is_ours(self):
        self.assertTrue(self._platform_notifications("noreply@legacy.example.com"))

    def test_message_written_in_odoo_is_not_filtered(self):
        self.assertTrue(
            self._platform_notifications(
                "candidate@example.org", message_type="comment"
            )
        )

    def test_own_notification_addresses(self):
        domain = self.env["mail.alias.domain"]
        self.assertTrue(
            domain._is_own_notification_address(
                '"Our Company" <notifications@ours.example.com>'
            )
        )
        self.assertTrue(
            domain._is_own_notification_address("notifications@legacy.example.com")
        )
        self.assertFalse(
            domain._is_own_notification_address("notifications@example.org")
        )
        self.assertFalse(domain._is_own_notification_address("jobs@ours.example.com"))
        self.assertFalse(domain._is_own_notification_address(False))
