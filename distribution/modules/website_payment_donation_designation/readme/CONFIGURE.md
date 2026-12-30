Go to *Invoicing \> Configuration \> Donation Designations* and create one
analytic account per thing donors may give to. Its name is what donors read;
translate it if your website has several languages. *Donation Order* sets the
order of the list. The *Project* analytic plan is filled in: there is nothing to choose.

Leave the list empty and the donation page stays as it was.

To preselect a designation:

- in a link, add its database id:
  `/donation/pay?donation_designation_id=12`;
- on a *Donation Button* block, add the attribute
  `data-donation-designation="12"` to the block, in the HTML editor.

The journal entry, and therefore the analytic line, exists only if the payment
method of the provider's journal has an outstanding account.
