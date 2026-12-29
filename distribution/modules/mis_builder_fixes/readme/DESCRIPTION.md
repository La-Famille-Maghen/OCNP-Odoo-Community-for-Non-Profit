Temporary fix for `mis_builder`, until it is included upstream: every report was downloaded under the
same file name, so that a balance sheet and an income statement could not be told apart. PDF and XLSX
files are now named after the report instance.

This module should disappear as the fix reaches `mis_builder`.
