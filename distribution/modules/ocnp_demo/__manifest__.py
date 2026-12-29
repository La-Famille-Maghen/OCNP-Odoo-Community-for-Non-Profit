# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "OCNP : association d'exemple (La Famille Maghen)",
    "summary": "Facultatif : la fiche publique de La Famille Maghen "
    "et des opérations inventées",
    "version": "19.0.1.0.0",
    "category": "Productivity",
    "author": "La Famille Maghen",
    "website": "https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit",
    "license": "AGPL-3",
    "depends": [
        "contacts",
        "crm",
        "l10n_fr_association",
        "partnership",
        "project",
        "website_event",
        "website_partner",
    ],
    "data": [
        "data/association.xml",
        "data/site.xml",
        "data/adhesions.xml",
        "data/contacts.xml",
        "data/dons_cotisations.xml",
        "data/missions.xml",
        "data/evenements.xml",
        "data/vie_associative.xml",
        "data/partenariats.xml",
    ],
    "installable": True,
}
