# Faire signer un document

Préparer un document PDF, l'envoyer à une personne qui le signe en ligne, et garder l'exemplaire
signé. Menu **Signature**.

> C'est une **signature simple** : l'image de la signature est posée sur le PDF, sans certificat. Ce
> n'est ni une signature avancée ni une signature qualifiée au sens du règlement européen eIDAS. Pour
> un acte qui engage lourdement l'association, demandez conseil, ou passez par un
> [service dédié](installation-reelle.md#9-brancher-la-signature-électronique-facultatif).

Ce guide a été joué à l'écran le 28 décembre 2026, avec le compte administrateur pour préparer, puis
pour signer un compte portail et une personne sans compte. Le 29 décembre, une personne sans compte a
signé **au doigt**, sur un écran de téléphone simulé. Un vrai téléphone et l'envoi des courriels par
un vrai fournisseur n'ont pas été essayés.

## Réglages de départ

Le [rôle](../roles.md) « Secrétaire » comprend le droit de préparer les signatures : la personne qui
l'a n'a rien d'autre à faire. Personne d'autre ne l'a d'office, **pas même l'administrateur**.

Pour le donner à quelqu'un d'autre, avec le compte administrateur :

1. **Sans rôle** : **Paramètres > Utilisateurs & Sociétés > Utilisateurs**, ouvrez la fiche, onglet
   **Droits d'accès**, ligne **Signature** : choisissez **Administrateur**, qui permet de créer des
   modèles. Les deux autres niveaux permettent seulement d'envoyer des demandes et de les suivre, les
   siennes ou toutes.
2. **Avec un autre rôle** (un rôle remplace les droits cochés à la main) : **Paramètres >
   Utilisateurs & Sociétés > User Roles**, ouvrez le rôle, onglet **Groupes**, ajoutez
   **Signature / Administrateur**.

Ce niveau permet aussi de supprimer des modèles, des demandes et les lignes du journal d'une demande :
réservez-le à peu de personnes.

Quand toutes les signatures sont là, chaque signataire reçoit le document signé en PDF. Pour ne pas
l'envoyer : **Paramètres > Signature OCA**, décochez **Envoyer aux signataires une copie du document
complété signé**, puis **Enregistrer**.

Il faut aussi un [serveur d'envoi de courriels](candidatures.md#faire-arriver-et-partir-les-courriels) :
sans lui, personne n'est prévenu.

## Préparer un modèle

1. **Signature > Modèles > Nouveau**.
2. Saisissez le **Nom**, ajoutez le PDF dans **Données**, enregistrez.
3. Cliquez sur **Configurer**. Le document s'affiche.
4. Faites un **clic droit** à l'endroit voulu et choisissez le champ : **Signature**, ou un champ à
   remplir (nom, adresse de courriel, téléphone, texte, case).
5. Déplacez ou agrandissez le champ avec ses deux poignées. Un clic sur le champ permet de le rendre
   obligatoire, ou de le supprimer. Tout s'enregistre seul.

## Envoyer pour signature

1. Sur la carte du modèle, cliquez sur **Envoyer**.
2. Choisissez la personne (colonne **Contact**) en face de chaque rôle du document.
3. Ajoutez un message si vous le souhaitez, puis cliquez sur **Générer et signer**.

La demande est créée et la personne reçoit un courriel avec un lien. Malgré son nom, ce bouton ne
signe rien à votre place.

## Signer

La personne n'a pas besoin de compte : le lien du courriel ouvre le document. Ne transférez pas ce
courriel, **quiconque a le lien peut signer**.

1. Cliquez sur le champ. Choisissez une signature **Automatique**, **Dessiner** ou **Charger**, puis
   **Adopter & Signer**.
2. Cliquez sur **Valider et envoyer le document**.

Une personne qui a un compte portail retrouve aussi ses documents dans **Mon compte >
Demandes de signature**.

## Suivre et retrouver

**Signature > Demandes** montre chaque demande et le nombre de signatures reçues. Le document signé
se télécharge depuis la fiche de la demande ; le signataire le retrouve dans son courriel, sous le nom
de la demande, et dans **Mon compte**.

---

Les textes de ce guide sont sous licence [CC BY-SA 4.0](../../LICENSES/CC-BY-SA-4.0.txt).
