Saving an automation rule, or adding a custom field, makes Automation Rules
remove the `create`, `write` and `unlink` methods it patched. It removes them
from every model, the patches of Audit Log included. Audit Log believes its
patches are still in place: it stops logging these changes, without any error,
until the server restarts.

This module makes Audit Log patch the methods again. It is installed
automatically when both `auditlog` and `base_automation` are.
