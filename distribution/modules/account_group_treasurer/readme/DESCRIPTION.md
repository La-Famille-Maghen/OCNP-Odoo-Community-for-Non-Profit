In Odoo Community, recording bank statements needs accounting groups that the
user form does not offer: nobody, not even the administrator, can record one.

This module adds a *Treasurer* role on the user form. It implies the full
accounting features group (*Show Full Accounting Features*): the right to
record and reconcile bank statements is not enough to import them with the
OCA `account_statement_import_file` wizard, which needs that group.

The module gives the role to nobody.
