# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).


def post_init_hook(env):
    # auditlog ships its purge (180 days) switched off: logs would be kept forever
    env.ref("auditlog.ir_cron_auditlog_autovacuum").active = True
    # Session identifiers recorded before this module
    sessions = env["auditlog.http.session"]
    for session in sessions.search([("name", "!=", False)]):
        session.name = sessions._session_digest(session.name)
