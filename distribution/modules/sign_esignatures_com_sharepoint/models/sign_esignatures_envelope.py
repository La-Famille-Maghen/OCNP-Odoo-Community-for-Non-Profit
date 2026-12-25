from odoo import api, fields, models
from odoo.fields import Domain


class SignEsignaturesEnvelope(models.Model):
    _inherit = "sign.esignatures.envelope"

    sharepoint_reference = fields.Char(
        string="SharePoint copy",
        readonly=True,
        copy=False,
        help="Web address of the copy. The archive in Odoo remains the reference.",
    )
    sharepoint_sync_error = fields.Text(
        string="SharePoint error", readonly=True, copy=False
    )

    @api.model
    def _get_workflow_fields(self):
        return super()._get_workflow_fields() | {
            "sharepoint_reference",
            "sharepoint_sync_error",
        }

    @api.model
    def _get_pending_archive_domain(self):
        return Domain.OR(
            [
                super()._get_pending_archive_domain(),
                [("sharepoint_reference", "=", False)],
            ]
        )

    def _publish_signed_document(self):
        res = super()._publish_signed_document()
        self._sync_to_sharepoint()
        return res

    def _sync_to_sharepoint(self):
        """Copy the PDF already kept in Odoo: nothing is downloaded again."""
        self.ensure_one()
        if self.sharepoint_reference or not self.signed_document_id:
            return
        result = self.env["sign.esignatures.sharepoint.client"].upload_document(
            self.signed_document_id.name, self.signed_document_id.raw
        )
        if result.get("status") == "accepted":
            self.sudo().write(
                {
                    "sharepoint_reference": result["web_url"],
                    "sharepoint_sync_error": False,
                }
            )
        else:
            self.sudo().sharepoint_sync_error = result.get(
                "error_message"
            ) or self.env._("Unknown error.")
