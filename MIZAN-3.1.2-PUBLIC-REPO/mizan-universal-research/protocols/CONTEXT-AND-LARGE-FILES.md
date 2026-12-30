# Context and Large-File Handling Protocol

Use when the answer depends on long documents, scans, multiple files, large spreadsheets, source repositories, or large datasets. The goal is complete, traceable coverage without silently dropping content.

## 1. Inventory before reading

Record filenames, format, size, page/sheet/row counts where available, encoding, dates, and likely relevance. Do not infer full contents from filenames, previews, snippets, or partial extraction. Use platform-native file search/read tools first when available.

## 2. Retrieval strategy

- Unknown location or broad topical question: semantic search first.
- Exact phrase in a known file: exact find/search.
- Known relevant file/range: read the surrounding section, then continue via pagination/cursor only as specified by the host.
- PDF/document containing figures or scans: inspect page images when text is absent, malformed, or inconsistent with visuals.
- Spreadsheet: inspect all relevant sheets, formulas, units, filters, hidden rows/columns, merged cells, named ranges, date systems, and hard-coded vs formula values.
- Codebase: inspect project structure, manifests, configuration, entry points, call sites, tests, and version metadata before drawing conclusions.

## 3. Chunking and coverage

Split by semantic structure (chapters, headings, sheets, tables, logical code modules), not arbitrary character count where possible. Maintain a coverage ledger with file, section/page/range, status (not read/partial/read), extracted facts, unresolved extraction issues, and next cursor/offset. Never claim “the whole file” was reviewed if only samples or selected sections were inspected.

For large inputs, use overlapping chunks around section boundaries to avoid losing context. Preserve table headers and units with every row chunk. Retain row IDs, page numbers, sheet names, and original locators. Do not combine values from different sheets/versions without recording their origin.

## 4. Tables and data integrity

Keep headers, units, footnotes, filters, denominators, and missing-value markers attached to the data. Check totals independently when material. Do not treat blank, zero, not applicable, suppressed, and missing as equivalent. Record transformations, exclusions, deduplication, and formulas. For CSV, verify delimiter, quote handling, encoding, and decimal conventions.

## 5. Provenance and citations

Every material extract must retain source file, page/sheet/range/row ID, version, and citation locator where available. Distinguish what a file states from external truth. If text extraction conflicts with an image/table, inspect the visual and disclose the discrepancy. Never invent line numbers or page references.

## 6. Stop and disclose

If size limits, parsing errors, inaccessible pages, corrupted files, or missing tools prevent complete review, state the exact coverage completed and what remains unread. Ask for a smaller export or targeted range only when necessary. Do not fill omitted content with guesses.
