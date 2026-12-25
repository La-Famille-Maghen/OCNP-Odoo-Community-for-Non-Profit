When an incoming message cannot be processed (no route found, error in the
target model, rejected value...), Odoo writes an INFO line in its log, then
marks the message as read on an IMAP server, or **deletes** it from a POP
server. The message is not tried again and nobody is told: a job application or
a data protection request can be lost.

This module keeps such a message in Odoo, with the reason of the failure, so
that it can be read, processed again or deleted. It logs an error without any
content of the message, which an error tracker can pick up.
