Odoo can create the invoice of an online order as soon as it is paid, but the setting is off on a
new database: each paid order then waits to be invoiced by hand.

Installing this module turns the setting on. The invoice is created, marked as paid and sent by
email to the customer.

Odoo refuses to post that invoice when an internal user pays online while the company bank account
is not trusted. The bank account, useless on a paid invoice, is then left off it, as Odoo already does
for visitors and portal users.
