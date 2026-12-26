With User Roles, the rights of a user change when the role changes. When the
change is made on the role, and not on the user, Audit Log does not see the
groups of the user change.

This module adds Audit Log rules on roles and on role assignments: who was given
or lost a role, with its dates, and who changed a role. It installs itself when
the security rules of Audit Log and User Roles are both installed.

A role that ends on its "To" date leaves no new entry: the date is recorded when
it is typed.

Installation fails if a rule already exists for one of the two models: remove it
first.
