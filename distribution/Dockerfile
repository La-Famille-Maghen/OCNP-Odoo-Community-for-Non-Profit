# Image officielle figée par son empreinte (Odoo 19.0-20260908), plus la seule bibliothèque qu'un
# module verrouillé demande et qu'elle ne contient pas.
FROM odoo:19.0@sha256:a627eda6b4154eead21c4fca55f84f1671d870ca111aa57f93ca305861bc4613

USER root
RUN pip3 install --no-cache-dir --break-system-packages "sentry_sdk==2.22.0"
USER odoo
