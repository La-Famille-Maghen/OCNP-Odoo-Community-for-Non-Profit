The domain of the list address must be declared in
*Settings > Technical > Email > Alias Domains*. No other setting is required.

If your lists also live on a domain that is not an alias domain, add it to the
`mail_gateway_original_sender.list_domains` system parameter (comma-separated).
Only add domains you own: the lists of these domains are trusted to name the
author of a message.

The list must set `List-ID` and `X-Original-From`, as Google Groups does.
