# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

# (record, field, wrong French wording, right one)
WRONG_WORDINGS = [
    (
        "subscription_oca.subscription_stage_ready",
        "name",
        "Raison",
        "Prêt à démarrer",
    ),
    (
        "subscription_oca.selection__sale_subscription_stage__type__pre",
        "name",
        "Raison",
        "Prêt à démarrer",
    ),
]


def post_init_hook(env):
    installed = env["res.lang"].get_installed()
    french = [code for code, _name in installed if code.startswith("fr")]
    for xmlid, field, wrong, right in WRONG_WORDINGS:
        record = env.ref(xmlid, raise_if_not_found=False)
        for lang in french:
            # Only the known mistake: a name chosen by the association is kept.
            if record and record.with_context(lang=lang)[field] == wrong:
                record.with_context(lang=lang)[field] = right
