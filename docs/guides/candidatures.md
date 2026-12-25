# Candidatures

Réunir les candidatures (bénévolat, stage, emploi), les rattacher au bon poste et en accuser
réception.

> Les courriels de ce guide sont **fabriqués**. La réception et l'envoi ont été essayés avec un
> serveur de courrier d'essai installé sur la même machine, **pas avec un fournisseur de courrier**.

## Réglages de départ

À faire une fois, avec le compte administrateur.

### 1. Les postes et leur référence

1. Ouvrez **Recrutement**, cliquez sur **Nouveau** et nommez le poste.
2. Sur la carte du poste, cliquez sur **Configurer**, puis saisissez la **Référence** dans l'onglet
   **Détails**, par exemple `BENEVOLE-SECRETARIAT-26`.
3. Dans votre annonce, demandez de citer cette référence dans l'objet du courriel.

### 2. Retirer le message automatique de la première étape

Odoo envoie déjà un message à l'arrivée sur l'étape **Nouveau**. Si vous activez l'accusé de
réception ci-dessous, retirez ce message pour ne pas en envoyer deux :

1. Ouvrez les candidatures d'un poste.
2. Sur la colonne **Nouveau**, cliquez sur la roue dentée, puis sur **Modifier**.
3. Videz **Modèle d'e-mail** et enregistrez.

### 3. Activer l'accusé de réception (facultatif)

Aucun accusé n'est envoyé par ces modules tant que vous ne l'avez pas demandé.

1. **Paramètres**, tout en bas : **Activer le mode développeur**.
2. Relisez le texte dans **Paramètres > Technique > Modèles d'e-mail**, modèle
   **Recrutement : accusé de réception**.
3. **Paramètres > Technique > Paramètres système > Nouveau** : clé
   `hr_recruitment_mail_triage.send_ack_enabled`, valeur `1`.

Une réponse à cet accusé part vers l'adresse de courriel de la société : surveillez cette boîte.

### 4. Les candidatures envoyées à l'assistance

Certaines personnes écrivent à l'adresse de l'assistance. Un ticket qui porte un PDF et des mots de
candidature devient une candidature. La liste de ces mots suit la langue de la société. En
français : « candidature », « postuler », « CV », « lettre de motivation », « demande de stage »,
« alternance », « offre d'emploi », « devenir bénévole », « mission de bénévolat », entre autres.

Pour la changer, ajoutez dans les paramètres système la clé
`hr_recruitment_helpdesk_mgmt.application_keywords`, avec vos mots séparés par des virgules : ils
remplacent alors la liste prévue.

Pour qu'une équipe garde tous ses messages, cochez **Jamais transmis au recrutement** sur sa fiche
(**Assistance > Configuration > Les équipes**). Les équipes dont l'adresse est `dpo` ou `privacy`
ne sont jamais transmises.

## Faire arriver et partir les courriels

À faire une fois, par la personne qui s'occupe du serveur, avec le mode développeur activé.

1. **Le domaine des adresses** : **Paramètres > Paramètres généraux**, rubrique **E-mails**, champ
   **Domaine alias**, par exemple `votre-association.org`.
2. **Le courrier sortant** : **Paramètres > Technique > Serveurs de messagerie sortants > Nouveau**,
   avec les informations de votre fournisseur, puis **Test de connexion**. Ce test demande que votre
   fiche d'utilisateur porte une adresse e-mail.
3. **Le courrier entrant** : **Paramètres > Technique > Serveurs de messagerie entrants > Nouveau**
   (IMAP ou POP), puis **Tester & confirmer**. Odoo relève ensuite la boîte toutes les cinq minutes ;
   **Récupérer maintenant** le fait tout de suite.

   > **Un courriel que le traitement rejette n'est pas perdu.** Odoo seul le marque comme lu (IMAP)
   > ou le **supprime** de la boîte (POP), sans prévenir. OCNP en garde une copie, avec la cause, dans
   > **Paramètres > Technique > E-mail > Courriels reçus en échec** (mode développeur) : corrigez,
   > puis cliquez sur **Réessayer**. La fiche du serveur entrant en affiche le nombre. Les copies sont
   > effacées après 90 jours.

4. **L'adresse de recrutement** : **Paramètres > Technique > Alias > Nouveau** : nom `recrutement`,
   **Modèle concerné** : **Candidat**. Chez votre fournisseur, les messages envoyés à cette adresse
   doivent arriver dans la boîte relevée.

## Au quotidien

1. **Recrutement > Candidatures > Toutes les candidatures**. Passez par cette liste : une
   candidature sans poste n'apparaît dans les colonnes d'aucun poste.

   ![Liste des candidatures avec leurs étiquettes](img/candidatures-liste.webp)

2. Regardez les étiquettes :

   | Étiquette | Ce que cela veut dire | Que faire |
   |---|---|---|
   | Poste à confirmer | aucun poste reconnu | choisissez le **Poste** sur la fiche, puis retirez l'étiquette |
   | Probablement pas une candidature | pas de PDF, message automatique ou retour de votre propre accusé | vérifiez, puis supprimez à la main si besoin : rien n'est supprimé d'office |
   | Venue de l'assistance | arrivée par l'assistance, le ticket est archivé | traitez-la comme les autres |
   | Expéditeur masqué par un relais | un intermédiaire, par exemple un site d'annonces, masque l'expéditeur : pas d'accusé | cherchez l'adresse dans le message |
   | Identité lue dans un courriel relayé | nom et adresse lus dans le message relayé (option) | vérifiez-les |

   Les deux dernières n'ont pas été essayées à l'écran. Vous pouvez renommer les étiquettes dans
   **Recrutement > Configuration > Étiquettes**.

3. Ouvrez une candidature. Sous la fiche, vous retrouvez le message reçu, le CV, une note sur le
   rattachement au poste et l'accusé de réception.

   ![Courriel reçu et accusé de réception sous la fiche](img/candidature-accuse.webp)

4. Faites avancer la candidature dans la barre d'étapes, ou cliquez sur **Refuser**.

## L'évaluation des CV par IA

Un module d'évaluation des CV est installé, mais **désactivé**, et ce guide ne l'active pas.
L'activer envoie le texte des CV à un service extérieur : informez d'abord les personnes qui
postulent, vérifiez vos obligations sur les données personnelles et les conditions du service. Voir
ses [réglages](../../distribution/modules/hr_recruitment_ai_screening/readme/CONFIGURE.md).

## Ce que ce guide ne couvre pas

- Les réglages propres à chaque fournisseur de courrier. Pour la réception, seul le type POP a été
  essayé.
- La publication des annonces sur le site.
- Les droits d'une personne qui n'a pas le compte administrateur.

[Retour aux guides](README.md)
