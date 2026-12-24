Mailing lists such as Google Groups or Mailman rewrite the `From` header with
their own address when the author's domain enforces DMARC. When such a list feeds
the Odoo mail gateway:

- records created from e-mail get the list address instead of the author;
- the gateway loop protection counts every relayed message against the same
  sender, silently ignores the messages above
  `mail.gateway.loop.threshold` and sends a bounce for each of them.

This module restores the author from `X-Original-From` when the message was
rewritten by a list hosted on one of your own domains: your mail alias domains,
and any other you declare.

It keeps `From` unchanged when the header would designate an internal user or an
address of your own domains.
