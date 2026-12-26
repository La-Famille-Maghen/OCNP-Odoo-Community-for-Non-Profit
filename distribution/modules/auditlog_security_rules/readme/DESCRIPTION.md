The Audit Log module records nothing until rules are written. This module adds
the rules for security events:

- creation, change and removal of users, groups, access rights and record rules;
- sign-ins, password changes and two-factor authentication being switched on or
  off, without any value.

It also hardens what Audit Log keeps:

- fields that look like secrets (password, token, secret, API key) are never
  copied into the log, by these rules or by any other;
- the identifier of a web session is stored as a digest, since the identifier
  alone is enough to take over the session;
- the scheduled purge of logs older than 180 days, shipped switched off, is
  switched on.

Failed sign-ins and the creation of API keys are not recorded: failed sign-ins
are in the server log.
