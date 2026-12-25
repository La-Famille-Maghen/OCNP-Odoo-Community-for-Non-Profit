Nothing is sent until you set these system parameters (*Settings, Technical,
System Parameters*), all prefixed with `hr_recruitment_mail_triage.`:

| Parameter | Meaning |
|---|---|
| `send_ack_enabled` | `1` to send acknowledgements. Check the e-mail template *Recruitment: acknowledgement of receipt* first. |
| `relay_identity_recovery_enabled` | `1` to read the applicant's identity in relayed e-mails. |
| `relay_name_pattern` | Regular expression read on the subject, with a group `name`. The default expects *…: Name applied to …*. |
| `platform_names` | Comma-separated names of the job boards you use, never taken for applicants. |
| `public_email_domains` | Comma-separated e-mail providers on which a relayed applicant's address is trusted. |

The recognition of your own addresses comes from `mail_gateway_no_echo`.

In standard Odoo, a recruitment stage with an e-mail template sends it to new
applications: remove it from your first stage to avoid two messages.
