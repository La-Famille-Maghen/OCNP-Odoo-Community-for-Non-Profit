# France - Type de congé payé par défaut

Pour une société française, Odoo rend obligatoire dans les paramètres le « Type de congé payé de la
société » (module `l10n_fr_hr_holidays`) mais le laisse vide. Tant qu'il n'est pas rempli, **aucun
autre réglage ne peut être enregistré** (taxes, listes de prix…), avec pour seul message
« Champs obligatoires manquants ».

Ce module y met le type standard « Congés payés » à son installation, seulement pour les sociétés
françaises qui n'ont rien choisi. Il s'installe tout seul avec les congés. Ce réglage ne sert qu'au
calcul des congés des salariés à temps partiel ; il se change dans *Paramètres > Employés*.

Limite : une société créée après l'installation, ou passée en France ensuite, doit faire le choix
à la main.

Licence AGPL-3.
