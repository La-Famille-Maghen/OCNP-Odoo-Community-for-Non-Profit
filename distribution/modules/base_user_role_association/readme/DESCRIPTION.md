Three roles of `base_user_role` for an association:

- **Secretary**: contacts, sales (memberships), invoicing, projects, events, helpdesk, documents,
  mailings and signatures (`sign_oca` *Administrator*, the only right that can prepare a template);
- **Volunteer**: projects, the event registration desk and the documents;
- **Treasurer**: the `account_group_treasurer` rights.

Give a role on the user form, tab *User Roles*. **A role replaces the rights ticked directly on the
user**: a person who is both secretary and treasurer holds both roles. Removing someone's last role
removes all their rights. Do not give a role to the administrator account, nor to a portal account
(it would become an internal user).

Any internal user can read every contact. For a volunteer who only needs their own missions, use a
portal account instead of this role.
