Incoming mail servers using SSL/TLS do not check the certificate they are
presented with: Odoo passes no SSL context to `imaplib` and `poplib`, whose
default accepts any certificate. Anyone able to intercept the connection can
read the password and the messages.

This module verifies the certificate chain and the server name, for IMAP and
POP.
