from odoo import api, fields, models
from odoo.tools import format_date


class SignEsignaturesTemplate(models.Model):
    _name = "sign.esignatures.template"
    _description = "eSignatures.com template"
    _order = "name"

    name = fields.Char(required=True, translate=True)
    provider_template_id = fields.Char(
        string="Template ID",
        required=True,
        help="Identifier of the template at eSignatures.com.",
    )
    sms_code_required = fields.Boolean(
        string="SMS code required",
        help="The signer always has to type a code received by SMS before signing.",
    )
    field_ids = fields.One2many(
        "sign.esignatures.template.field", "template_id", string="Fields to fill"
    )
    active = fields.Boolean(default=True)

    def _get_placeholder_values(self, envelope):
        """Return (placeholder_fields for the API, labels of the missing ones)."""
        self.ensure_one()
        values, missing = [], []
        for line in self.field_ids:
            value = line._get_value(envelope)
            if line.required and not value:
                missing.append(line._get_source_label())
            values.append(
                {
                    "placeholder_key": line.placeholder_key,
                    "replace_with_text": value or "",
                }
            )
        return values, missing


class SignEsignaturesTemplateField(models.Model):
    _name = "sign.esignatures.template.field"
    _description = "Placeholder of an eSignatures.com template"
    _order = "sequence, id"

    template_id = fields.Many2one(
        "sign.esignatures.template", required=True, ondelete="cascade", index=True
    )
    sequence = fields.Integer(default=10)
    placeholder_key = fields.Char(
        string="Placeholder",
        required=True,
        help="Key of the placeholder in the eSignatures.com template.",
    )
    source = fields.Selection(
        [
            ("signer_name", "Signer name"),
            ("signer_email", "Signer e-mail"),
            ("signer_phone", "Signer phone"),
            ("signer_address", "Signer address"),
            ("third_signer_name", "Third signer name"),
            ("third_signer_email", "Third signer e-mail"),
            ("association_signer_name", "Our signatory"),
            ("signature_place", "Place of signature"),
            ("send_date", "Date of sending"),
            ("fixed", "Fixed text"),
        ],
        string="Filled with",
        required=True,
        default="fixed",
    )
    fixed_value = fields.Char(string="Text")
    required = fields.Boolean(
        help="The envelope is not sent if this value is empty.",
    )

    _placeholder_uniq = models.Constraint(
        "unique(template_id, placeholder_key)",
        "Each placeholder can only appear once in a template.",
    )

    def _get_value(self, envelope):
        self.ensure_one()
        if self.source == "fixed":
            return self.fixed_value
        if self.source == "send_date":
            # Written in the company's language, whoever sends it.
            return format_date(
                self.env,
                fields.Date.context_today(envelope),
                lang_code=envelope.company_id.partner_id.lang,
            )
        return envelope[self.source]

    @api.model
    def _get_source_labels(self):
        return dict(self._fields["source"]._description_selection(self.env))

    def _get_source_label(self):
        self.ensure_one()
        if self.source in ("fixed", "send_date"):
            return self.placeholder_key
        return self._get_source_labels()[self.source]
