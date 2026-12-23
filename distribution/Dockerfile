# Image officielle figée par son empreinte (Odoo 19.0-20260908), plus les deux bibliothèques qui lui
# manquent pour le module `sentry` : sentry_sdk, et packaging, qu'Odoo exige pour lire la contrainte
# de version déclarée par ce module.
FROM odoo:19.0@sha256:a627eda6b4154eead21c4fca55f84f1671d870ca111aa57f93ca305861bc4613

USER root
RUN pip3 install --no-cache-dir --break-system-packages "packaging==25.0" "sentry_sdk==2.22.0"
# Les modules d'OCNP (dossier modules/) sont lus à côté des modules téléchargés.
RUN mkdir -p /mnt/ocnp-addons \
    && sed -i 's|^addons_path = .*|&,/mnt/ocnp-addons|' /etc/odoo/odoo.conf
USER odoo
