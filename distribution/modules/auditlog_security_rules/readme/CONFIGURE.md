Nothing to configure: the rules are active once the module is installed.
Restart the server after installing it, so that Audit Log hooks the models once
every module is loaded. Logs are under *Settings > Technical > Audit*, for
administrators.

Setting the rule on users back to draft also stops the record of sign-ins,
password changes and two-factor authentication. To keep logs for another
duration, change the code of the scheduled action *Auto-vacuum audit logs*.

Installation fails if a rule already exists for one of the four models: remove
it first.
