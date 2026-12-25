Add to the Odoo configuration file (secrets stay out of the database):

```ini
[sign_esignatures_com]
api_token = <your eSignatures.com token>
; Optional: without it, the webhook declared on your account is used.
webhook_url = https://<your Odoo>/esignatures/webhook
; Optional: 1 sends demo contracts, free of charge and stamped as such.
test_mode = 0
```

The webhook `/esignatures/webhook` checks the HMAC signature of eSignatures.com. If the
server holds several databases, set `dbfilter` so that it can be reached.

In Odoo:

1. Give users the group *Electronic signature: send* (or *manage*).
2. On the company, tab *Electronic signature*, choose the signatory and the place.
3. Under *Signatures > Templates*, create one record per eSignatures.com template.
4. On the same company tab, set how many months the messages received from
   eSignatures.com are kept in the event log (12 by default, 0 to keep them). The
   daily cleanup of Odoo erases the older ones; the events themselves stay.
