When someone answers from their own mailbox a message that Odoo also receives,
they have already chosen who gets it. Odoo still copies it to the external
followers of the document, for instance the job board that relayed an
application.

This module does not copy to external followers an incoming e-mail that was
already addressed to an outside address. An e-mail addressed only to your own
domains is passed on as usual.

It also tells other modules whether an address is one of the technical addresses
of the database (default sender, catchall, bounce).
