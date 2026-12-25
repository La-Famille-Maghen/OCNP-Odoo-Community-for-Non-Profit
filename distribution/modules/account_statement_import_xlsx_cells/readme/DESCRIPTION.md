Fixes the reading of XLSX bank statements by `account_statement_import_sheet_file_xlsx`, which turns
every cell into text before reading it:

- with a comma as decimal separator, the usual French setting, amounts were multiplied by 10
  (1 234,50 became 12 345) without any message;
- with no header line declared, the title line was read as a transaction and the import was refused;
- empty cells became the text "None", which could end up as a transaction label.

With this module, amounts keep their value whatever separator the column mapping declares. It is
installed automatically along with `account_statement_import_sheet_file_xlsx`.

The fix is meant to be proposed to the OCA; this module can then be removed.
