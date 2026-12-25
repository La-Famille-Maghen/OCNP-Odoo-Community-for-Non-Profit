"""Settings read from the Odoo configuration file, so that secrets stay out of
the database. No host or token has a default value: without it, the action
fails explicitly."""

from configparser import ConfigParser

from odoo.tools import config as odoo_config


def read_section(name):
    """Return section `name` of the configuration file as a dict."""
    path = odoo_config.get("config")
    if not path:
        return {}
    parser = ConfigParser(interpolation=None)
    parser.read(path)
    return dict(parser[name]) if parser.has_section(name) else {}


esignatures_config = read_section("sign_esignatures_com")
