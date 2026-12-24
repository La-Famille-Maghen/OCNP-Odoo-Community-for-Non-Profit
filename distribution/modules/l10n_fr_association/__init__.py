from . import models


def post_init_hook(env):
    env["account.chart.template"]._add_association_accounts()
