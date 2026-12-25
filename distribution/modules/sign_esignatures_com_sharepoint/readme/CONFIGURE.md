Create an application in Microsoft Entra ID with the Graph application permission
`Sites.Selected`, grant it write access to one site, then add to the Odoo
configuration file:

```ini
[sign_esignatures_com_sharepoint]
tenant_id = <directory ID>
client_id = <application ID>
client_secret = <secret>
site_id = <site ID>
```
