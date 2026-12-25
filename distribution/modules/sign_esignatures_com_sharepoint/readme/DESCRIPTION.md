Copy each signed PDF to a SharePoint document library, through Microsoft Graph.

The archive kept in Odoo remains the reference: the copy is retried by the same
scheduled action, and a failure never changes the state of the envelope.
