# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from email.message import EmailMessage

from odoo.tests import TransactionCase, tagged

from odoo.addons.mail.tests.common import mail_new_test_user

RELAY = "\"'Jane Doe' via Jobs\" <jobs@org.example.com>"
LIST_ID = "Jobs <jobs.org.example.com>"
JANE = "Jane Doe <jane@candidate.example.net>"


@tagged("post_install", "-at_install")
class TestOriginalSender(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env["mail.alias.domain"].create({"name": "org.example.com"})

    def _message(self, message_id="<1@test>", **headers):
        values = {
            "From": RELAY,
            "To": "jobs@org.example.com",
            "Subject": "Application",
            "Message-Id": message_id,
            "List-ID": LIST_ID,
            "X-Original-From": JANE,
        }
        values.update({k.replace("_", "-"): v for k, v in headers.items()})
        message = EmailMessage()
        for name, value in values.items():
            if value:
                message[name] = value
        message.set_content("Hello")
        return message

    def _email_from(self, **headers):
        parsed = self.env["mail.thread"].message_parse(self._message(**headers))
        return parsed["email_from"]

    def test_original_sender_restored(self):
        self.assertIn("jane@candidate.example.net", self._email_from())

    def test_ordinary_message_untouched(self):
        self.assertIn("jobs@org.example.com", self._email_from(List_ID=False))
        self.assertIn("jobs@org.example.com", self._email_from(X_Original_From=False))

    def test_sender_other_than_the_list_untouched(self):
        email_from = self._email_from(From="bob@elsewhere.example.org")
        self.assertIn("bob@elsewhere.example.org", email_from)

    def test_foreign_list_untouched(self):
        email_from = self._email_from(
            From="list@other.example.org", List_ID="<list.other.example.org>"
        )
        self.assertIn("list@other.example.org", email_from)

    def test_list_on_another_of_your_domains(self):
        headers = {
            "From": "jobs@lists.example.org",
            "List_ID": "<jobs.lists.example.org>",
        }
        self.assertIn("jobs@lists.example.org", self._email_from(**headers))
        self.env["ir.config_parameter"].sudo().set_param(
            "mail_gateway_original_sender.list_domains",
            "example.edu, Lists.Example.org",
        )
        self.assertIn("jane@candidate.example.net", self._email_from(**headers))
        # An address of that domain is now a colleague's
        email_from = self._email_from(
            X_Original_From="ceo@lists.example.org", **headers
        )
        self.assertIn("jobs@lists.example.org", email_from)

    def test_inconsistent_original_headers_untouched(self):
        email_from = self._email_from(X_Original_Sender="eve@example.net")
        self.assertIn("jobs@org.example.com", email_from)

    def test_cannot_impersonate_own_domain(self):
        email_from = self._email_from(X_Original_From="ceo@org.example.com")
        self.assertIn("jobs@org.example.com", email_from)

    def test_cannot_impersonate_internal_user(self):
        mail_new_test_user(self.env, login="staff", email="staff@example.net")
        email_from = self._email_from(X_Original_From="staff@example.net")
        self.assertIn("jobs@org.example.com", email_from)

    def test_relayed_authors_not_mistaken_for_a_loop(self):
        """Every relayed message used to count against the list address."""
        # The loop protection only applies to models with a primary e-mail field
        self.patch(type(self.env["res.partner"]), "_primary_email", "email")
        parameters = self.env["ir.config_parameter"].sudo()
        parameters.set_param("mail.gateway.loop.threshold", 1)
        created = []
        for index in range(3):
            author = f"Author {index} <author{index}@example.net>"
            message = self._message(
                message_id=f"<loop-{index}@test>", X_Original_From=author
            )
            created.append(
                self.env["mail.thread"].message_process(
                    # thread_id=0: the route of an alias creating records
                    "res.partner",
                    message.as_string(),
                    thread_id=0,
                )
            )
        self.assertTrue(all(created), "no relayed message may be dropped")
