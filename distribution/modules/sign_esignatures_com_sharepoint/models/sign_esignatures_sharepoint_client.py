import logging
from urllib.parse import quote

import requests

from odoo import api, models

from odoo.addons.sign_esignatures_com.models.config import read_section

_logger = logging.getLogger(__name__)

REQUEST_TIMEOUT_SECONDS = 20
GRAPH_API_BASE_URL = "https://graph.microsoft.com/v1.0"
CONFIG_SECTION = "sign_esignatures_com_sharepoint"
CONFIG_KEYS = ("tenant_id", "client_id", "client_secret", "site_id")

sharepoint_config = read_section(CONFIG_SECTION)


class SignEsignaturesSharepointClient(models.AbstractModel):
    """Upload through Microsoft Graph with the client credentials flow. Methods
    return a dict with a `status` of `accepted` or `error` and never raise."""

    _name = "sign.esignatures.sharepoint.client"
    _description = "Microsoft Graph client for signed documents"

    def _error(self, message):
        return {"status": "error", "error_message": message}

    @api.model
    def _get_access_token(self, config):
        url = "https://login.microsoftonline.com/%s/oauth2/v2.0/token"
        try:
            response = requests.post(
                url % config["tenant_id"],
                data={
                    "grant_type": "client_credentials",
                    "client_id": config["client_id"],
                    "client_secret": config["client_secret"],
                    "scope": "https://graph.microsoft.com/.default",
                },
                timeout=REQUEST_TIMEOUT_SECONDS,
            )
        except requests.RequestException as exc:
            _logger.warning("Microsoft Graph authentication failed: %s", exc)
            return None, str(exc)
        if response.status_code >= 400:
            return None, self.env._(
                "Microsoft Graph authentication: HTTP %(status)s: %(text)s",
                status=response.status_code,
                text=response.text[:500],
            )
        try:
            return response.json()["access_token"], None
        except (ValueError, KeyError):
            return None, self.env._("Microsoft Graph answered without an access token.")

    @api.model
    def upload_document(self, filename, pdf_bytes):
        """Put `pdf_bytes` at the root of the site's document library."""
        config = {key: sharepoint_config.get(key) for key in CONFIG_KEYS}
        missing = [key for key in CONFIG_KEYS if not config[key]]
        if missing:
            return self._error(
                self.env._(
                    "SharePoint is not configured: %(keys)s missing from "
                    "[%(section)s] in the Odoo configuration file.",
                    keys=", ".join(missing),
                    section=CONFIG_SECTION,
                )
            )

        access_token, error_message = self._get_access_token(config)
        if not access_token:
            return self._error(error_message)

        url = "{}/sites/{}/drive/root:/{}:/content".format(
            GRAPH_API_BASE_URL,
            config["site_id"],
            quote(filename),
        )
        try:
            response = requests.put(
                url,
                headers={
                    "Authorization": f"Bearer {access_token}",
                    "Content-Type": "application/pdf",
                },
                data=pdf_bytes,
                timeout=REQUEST_TIMEOUT_SECONDS,
            )
        except requests.RequestException as exc:
            _logger.warning("Upload to SharePoint failed: %s", exc)
            return self._error(str(exc))
        if response.status_code >= 400:
            return self._error(
                self.env._(
                    "Upload to SharePoint: HTTP %(status)s: %(text)s",
                    status=response.status_code,
                    text=response.text[:500],
                )
            )
        try:
            web_url = response.json().get("webUrl")
        except ValueError:
            web_url = None
        if not web_url:
            return self._error(
                self.env._("Unexpected answer from SharePoint: %s", response.text[:500])
            )
        return {"status": "accepted", "web_url": web_url}
