Temporary fixes for `subscription_oca`, until they are included upstream:

- a recurring invoice could not be created when neither the product nor its category had an income
  account: the account of the sales journal is now used, as in OCA/contract#1511;
- in French, the subscription stage "Ready to start" read "Raison": it now reads "Prêt à démarrer".

This module should disappear as these fixes reach `subscription_oca` and its translations.
