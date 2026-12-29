Temporary fixes for `sign_oca`, until they are included upstream:

- the signed document sent by email was a file named `data`, without extension: it is now a PDF named
  after the request;
- the thank-you page announces that email, which was only sent when a company option was ticked: the
  option is now ticked by default, and ticked for existing companies when the module is installed;
- on a phone, the thank-you page was displayed as a desktop page, and the company logo took half of the
  screen above the document to sign (the logo height comes from OCA/sign#181);
- French translations of the signature screens that have none, filters and sorting of the portal
  list included.

This module should disappear as these fixes reach `sign_oca` and its translations.
