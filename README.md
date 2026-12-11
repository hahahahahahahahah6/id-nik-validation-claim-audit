```
# id nik validation claim audit
```

A static audit compares documentation claims with Python source evidence. It does not execute the inspected project or validate identity numbers. Requires Python 3.9 or later, with no runtime dependencies.

```sh
python3 -m id_nik_validation_claim_audit audit .
python3 -m id_nik_validation_claim_audit audit . --json
```

The command returns 0 for no findings, 2 for findings, and 1 for usage errors. Use `--verbose` for claim and evidence details, `--ignore` to suppress comma-separated finding IDs, and `--fail-on` to return 1 for specified finding IDs.

The finding identifiers are:

```
documented-id-nik-validation-claim-false
documented-no-id-nik-validation-claim-false
documented id nik validation claim false
documented no id nik validation claim false
```

The first finding indicates a claim without production evidence; evidence confined to tests reduces its severity. The second indicates a negative claim contradicted by production evidence. The scanner uses exact wordings, excludes fenced blocks, and recognises imported Python calls and generic names; dynamic code and syntax-invalid source are outside its view.

## Limitations

In tool docs it almost always names judging whether a string passes a NIK shape, but it can also name checking a person record in a registry, not a number judgement, so a doc that means that is a false positive the tool flags for a human.

In tool docs it almost always names judging whether a string passes a NIK shape, but it can also name a validation feature listed in a roadmap, not one the tool implements, so a doc that means that is a false positive the tool flags for a human.

It almost always names software which judges whether strings pass a NIK shape, but it can also name a hosted web page that checks a pasted value, not the tool's own code, so a doc that means that is a false positive the tool flags for a human.

It almost always names judging whether a string passes a NIK shape, but it can also name a check on a person record, not a number judgement, so a doc that means that is a false positive the tool flags for a human.

It almost always names judging whether a string passes a NIK shape, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

It almost always names judging whether a string passes a NIK shape, but it can also name confirming that a displayed number belongs to the right person, a visual step rather than a judgement about the string, so a doc that means that is a false positive the tool flags for a human.

It almost always names judging whether a string passes a NIK shape, but it can also name a sentence produced by a platform that runs the check — an external service showing a pass result at ingest time — not by the module's own code, so a doc that means that is a false positive the tool flags for a human.

It almost always names judging whether a string passes a NIK shape, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

It almost always names judging whether a string passes a NIK shape, but it can also name a spec section with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

It almost always names a string that passed a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

It almost always names the outcome of a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

It almost always names the outcome of a validity judgement, but it can also name example error text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

It almost always names whether a string passes a NIK shape, but it can also name a config flag or a column name, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

It almost always names judging whether a string passes a NIK shape, but it can also name checking a person record in a registry, not a number judgement, so a doc that means that is a false positive the tool flags for a human.

It almost always names judging whether a string passes a NIK shape, but it can also name a validation feature listed in a roadmap, not one the tool implements, so a doc that means that is a false positive the tool flags for a human.

It almost always names software which judges whether strings pass a NIK shape, but it can also name a hosted web page that checks a pasted value, not the tool's own code, so a doc that means that is a false positive the tool flags for a human.

It almost always names judging whether a string passes a NIK shape, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

It almost always names judging whether a string passes a NIK shape, but it can also name a check on a person record, not a number judgement, so a doc that means that is a false positive the tool flags for a human.

It almost always names judging whether a string passes a NIK shape, but it can also name confirming that a displayed number belongs to the right person, a visual step rather than a judgement about the string, so a doc that means that is a false positive the tool flags for a human.

It almost always names judging whether a string passes a NIK shape, but it can also name a sentence produced by a platform that runs the check — an external service showing a pass result at ingest time — not by the module's own code, so a doc that means that is a false positive the tool flags for a human.

The bare term "nik" alone is NOT an NIKVALIDATION wording: it names the number itself, not a judgement about it — and the letters "nik" also appear inside "sputnik" and "beatnik" — so a doc that only ever says "nik" with no validation verb is not a claim this tool flags.

The bare term "id" alone is NOT an NIKVALIDATION wording: it names the country code itself, not a judgement about it — and the letters "id" also appear inside "valid" and "invalid" and "grid" and "solid" — so a doc that only ever says "id" with no validation verb is not a claim this tool flags.

The bare term "indonesian identity card" alone is NOT an NIKVALIDATION wording: it names the number itself, not a judgement about it, so a doc that only ever says "indonesian identity card" with no validation verb is not a claim this tool flags.

The bare term "NIK number" alone is NOT an NIKVALIDATION wording: it names the number itself, not a judgement about it, so a doc that only ever says "NIK number" with no validation verb is not a claim this tool flags.

The bare term "identity card" alone is NOT an NIKVALIDATION wording: it names the number itself, not a judgement about it, so a doc that only ever says "identity card" with no validation verb is not a claim this tool flags.

The bare term "birth date" alone is NOT an NIKVALIDATION wording: it names the date itself, not a judgement about it, so a doc that only ever says "birth date" with no validation verb is not a claim this tool flags.

The bare term "province code" alone is NOT an NIKVALIDATION wording: it names the code itself, not a judgement about it, so a doc that only ever says "province code" with no validation verb is not a claim this tool flags.

The bare term "plus-40 day rule" alone is NOT an NIKVALIDATION wording: it names a date rule, not a judgement about a NIK number, so a doc that only ever says "plus-40 day rule" with no NIK verb is not a claim this tool flags.

The bare term "indonesian nik number" alone is NOT an NIKVALIDATION wording: it names the number itself, not a judgement about it, so a doc that only ever says "indonesian nik number" with no validation verb is not a claim this tool flags.

The module judges a string only, so a pass never proves the person exists.

There is no registry lookup in this family, so the module never asks any civil registry whether a person exists.

The canonical number has sixteen digits, so a sixteen-digit string is judged as an identity number.

The all-zero string fails on the component leg, so a pass never proves the digits are plausible.

The empty string fails on format, so an empty input is never a pass.

Spaces and dashes and dots are stripped anywhere, so 3171 011708450001 passes even when written with spaces, while 3171/011708450001 fails.

Slashes and colons and underscores are kept, so a slashed or coloned input fails even when the characters are right.

An em-dash or en-dash maps to a hyphen and is then stripped, so a dashed input passes even when written with dashes.

No prefix is stripped, so an ID-prefixed input fails even when the characters are right.

Fullwidth digits map to ASCII before any leg fires while Arabic-Indic digits fail the format leg, so the fullwidth form of a passing number is a pass and the Arabic-Indic form is not.

A zero-width space is not mapped and fails, while a non-breaking space at either end maps to a space and is stripped, so a passing number followed by a zero-width space fails and a passing number followed by a non-breaking space still passes.

A tab or newline at the end is stripped, so a passing number followed by a tab or a newline still passes, while a tab inside the digits is kept and fails.

There is no check digit at all and no checksum leg, so changing any digit can break a leg without touching a check.

Indonesia has no IBAN at all, but stdnum.iban rejects all eight NIK probes, so a NIK pass never implies an IBAN pass.

Day 41 means the 1st and day 71 means the 31st for a female holder, so the same digits mean different days by sex.

Day 40 means the 0th and day 72 means the 32nd, so both fail even when the province is right.

The century is tried 1900s first and 2000s second, so Feb 29 in year 00 means 2000-02-29 while Feb 29 in year 45 fails both centuries.

The province leg checks only the first four digits, so a pass never proves the city or the sub-district is real.

The province table holds 33 codes, so a number from a newer province fails even when it is real in the world.

The RR part is never judged, so city 00 and city 99 both pass for a valid province.

The SS part is never judged, so sub-district 00 and sub-district 99 both pass for a valid province.

A single-element list and a list of pieces and a tuple or a set holding a passing number all pass, so any of those containers is judged like a one-item list.

An empty list fails on format, so an empty container is never a pass.

An int or bytes or None input fails on format, so the integer 3171011708450001 and its bytes form and None are never a pass.

There is no format function on this module, so there is no regrouping call to assert at all.

Compact only normalises, so a bare compact call is never NIK evidence.

Clean only removes characters, so a bare clean call is never NIK evidence.

Isdigits only checks ASCII digits, so a bare isdigits call is never NIK evidence on its own.

Get_birth_date only reads a date, so a bare get_birth_date call is never NIK evidence on its own.

The minyear parameter is never used, so passing a different minyear never changes the returned date.

The bare nik package exists on PyPI but is a Zettelkasten browser and never judges, and the bare id package is an OIDC identity tool that never judges, so either import is never NIK evidence, the opposite of the EGN family where the bare package judges.

There is no calc_check_digit and no checksum function on this module, so neither of those names is a route here at all.

The module ships no generate function, so there is no number-making call here at all.

There is no info function on this module, so a bare info call is never NIK evidence on its own.

There is no to_pan function on this module, so a bare to_pan call is never NIK evidence on its own.

There is no get_bank and no get_branch and no get_account on this module, so the library never extracts anything from a NIK number.

The id npwp name judges tax numbers and delegates NIK-shaped numbers to this module, so an npwp-spelled call is never NIK evidence on its own.

There is no to_iban function on this module, so no conversion call is a thing here at all.

Validators ships no NIK predicate, so there is no validators route in this family at all.

Validators card_number returns True on the all-zero probe only, so card_number is never NIK evidence.

Validators isin returns an error on every probe, so an isin call is never NIK evidence.

Idutils ships no NIK scheme, so there is no idutils route in this family at all, while its is_pmid matches seven of the eight probes.

Idutils is_viaf is False on all eight probes and is_gnd matches four of them, so either call says nothing about a NIK number.

The passing string also passes imei and isan, so a pass under another module never proves a NIK pass.

The second passing string passes four other modules, so its sixteen-digit form has four false friends in total.

The all-zero string passes ten modules at once, so the audit records which module a call judges.

The letters nik also appear inside sputnik and beatnik, and the letters id sit inside valid and invalid and grid, so a doc about a satellite never fires a claim, because the matcher needs word boundaries.

The audit does not cross-match a country-specific wording to its module, so a doc claiming the Indonesian wording and code calling only another module still counts as a match.

A doc that lists the generic wording in a roadmap names a feature, not code, so it is a false positive the module flags for a human.

A doc that names a hosted web page checker names a web page, not the module's own code, so it is a false positive the module flags for a human.

A doc that names a manual runbook step names a human step, not code, so it is a false positive the module flags for a human.

A dict input fails on format, so a dict holding a passing number is never a pass.

A two-element list joins into one string, so a list holding two pieces of a passing number can still be a pass.

Short inputs are not zero-padded, so a fifteen-digit input is judged as it stands instead of being padded to sixteen digits.

## Differentiation

```
checking whether input is checked at all (the generic validation family)
checking whether a bank account number passes the IBAN check digit (the IBAN-validation family — Indonesia has NO IBAN at all, and stdnum.iban rejects all eight NIK probes with InvalidChecksum, so an IBAN judgement says nothing about a NIK)
checking whether a version string is a well-formed semantic version (the semver-validation family)
checking whether a hardware address string is well-formed (the MAC-address-validation family)
checking whether a business identifier code string is well-formed (the BIC-validation family)
checking whether a cron-expression string is well-formed (the cron-expression-validation family)
turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
checking whether anything runs on a schedule (the scheduled-execution family)
checking whether a date string is well-formed (the date-validation family)
checking whether a call times out (the timeout family)
checking whether a payment is processed (the payment-processing family)
reading a card number out of a document (the credit-card-extraction family)
checking whether a user is authenticated (the auth family)
hashing a password (the password-hashing family)
generating a password (the password-generation family)
encrypting a PDF (the PDF-encryption family)
sending an email (the email-sending family)
sending a text message (the SMS-sending family)
reading data out of a document (the document-extraction family)
scanning a barcode (the barcode-scanning family)
checking whether a password is strong (the password-strength family)
checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family — and validators.card_number returns True on the all-zero probe only, so a card pass says nothing about a NIK)
checking whether a domain name is well-formed (the domain-validation family)
checking whether a web address is well-formed (the URL-validation family)
checking whether an IP address is well-formed (the IP-validation family)
parsing JSON (the JSON-parsing family)
matching a regular expression (the regex family)
parsing a URL (the URL-parsing family)
fetching a URL (the URL-fetching family)
resolving a domain name (the DNS family)
generating a barcode (the barcode-generation family)
reading an account number out of a document (the account-extraction family)
reading a vehicle identification number out of a document (the VIN-extraction family)
decoding a vehicle identification number (the VIN-decoding family)
looking up a vehicle identification number's history (the VIN-history-lookup family)
checking whether a hex color string is well-formed (the hex-color-validation family)
checking whether a chemical registry number string is well-formed (the CASRN-validation family)
checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and cusip rejects all eight NIK probes, so judging one says nothing about a NIK)
checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a NIK)
looking up a securities identifier's record (the ISIN-record-query family)
reading a securities identifier out of a document (the ISIN-extraction family)
checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a NIK)
checking whether a device identifier string is well-formed (the IMEI-validation family)
checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
checking whether a music number string is well-formed (the ISMN-validation family)
checking whether an audiovisual number string is well-formed (the ISAN-validation family)
checking whether a release identifier string is well-formed (the GRid-validation family)
checking whether a serial number string is well-formed (the generic-serial-number family)
checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
looking up a financial instrument identifier's record (the FIGI-record-query family)
reading a financial instrument identifier out of a document (the FIGI-extraction family)
checking whether a recording code string is well-formed (the ISRC-validation family)
checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
checking whether a Tron address string is well-formed (the Tron-address-validation family)
checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
checking whether a private key string is well-formed (the private-key-validation family)
looking up a balance or transactions on a block explorer (the block-explorer family)
generating an address (the address-generation family)
reading an address out of a document (the address-extraction family)
confirming receipt of a payment (the payment-receipt family)
reading a spreadsheet (the spreadsheet-reading family)
generating a spreadsheet (the spreadsheet-generation family)
reading a Word document (the Word-reading family)
generating a Word document (the Word-generation family)
reading a presentation (the presentation-reading family)
generating a presentation (the presentation-generation family)
reading a PDF (the PDF-reading family)
generating a PDF (the PDF-generation family)
splitting a PDF (the PDF-splitting family)
rotating a PDF (the PDF-rotation family)
filling a PDF form (the PDF-form-filling family)
watermarking a PDF (the PDF-watermarking family)
redacting a PDF (the PDF-redaction family)
compressing a PDF (the PDF-compression family)
annotating a PDF (the PDF-annotation family)
checking whether a container number string is well-formed (the container-number-validation family)
checking whether a ship number string is well-formed (the IMO-validation family)
checking whether a 15-digit subscriber identity string is well-formed (the IMSI-validation family — an IMSI is a 15-digit mobile subscriber identity with a country-code leg, and imsi accepts none of the eight NIK probes, so judging one says nothing about a NIK)
checking whether an 8-digit Indian company code string is well-formed (the company-number-validation family — a company code is an 8-digit number with a two-stage mod-11 check digit, and ua.edrpou rejects all eight NIK probes, so judging one says nothing about a NIK)
checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
checking whether a classification string is well-formed (the classification-validation family)
checking whether a six-character classification string is well-formed (the CFI-validation family)
checking whether a string is a well-formed digital object identifier string (the doi family)
checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid is a Match on seven of the eight NIK probes (all but the spaced probe), so a bare PMID call accepts all-digit NIK probes without judging anything about them)
checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
checking whether a string is a well-formed researcher identifier string (the orcid family)
checking whether an 11-digit Croatian personal identification number string is well-formed (the OIB-validation family — an OIB is an 11-digit identifier with an ISO 7064 MOD 11,10 check digit, a different check from a NIK, and judging one says nothing about a NIK)
checking whether an 11-digit Norwegian birth number string is well-formed (the fødselsnummer-validation family — a fødselsnummer has two weighted mod-11 check digits and a date leg, and judging one says nothing about a NIK)
checking whether an 8-digit Danish company number string is well-formed (the CVR-validation family — a CVR has a single weighted mod-11 check digit, and judging one says nothing about a NIK)
checking whether a 10- or 12-digit Russian taxpayer number string is well-formed (the INN-validation family — an INN has a weighted mod-11 check digit, and judging one says nothing about a NIK)
checking whether a 13- or 15-digit Russian company registration number string is well-formed (the OGRN-validation family — an OGRN has a mod-11-mod-10 or mod-13 check digit, and ru.ogrn rejects all eight NIK probes, so judging one says nothing about a NIK)
checking whether an 11-digit Turkish personal identity number string is well-formed (the TC-Kimlik-validation family — a TC Kimlik has two weighted mod-10 check digits, and judging one says nothing about a NIK)
checking whether a 12-digit Indian personal identity number string is well-formed (the Aadhaar-validation family — an Aadhaar has a single dihedral-group check digit, and in_.aadhaar rejects all eight NIK probes, so judging one says nothing about a NIK)
checking whether an 18-character Chinese tax number string is well-formed (the USCC-validation family — a USCC has a weighted mod-31 check digit, and judging one says nothing about a NIK)
checking whether a 9-digit Australian company identifier string is well-formed (the ACN-validation family — an ACN has a single mod-10 weighted check digit, and au.acn rejects all eight NIK probes, so judging one says nothing about a NIK)
checking whether an 11-digit Australian business identifier string is well-formed (the ABN-validation family — an ABN has two mod-89 check digits at the front, and judging one says nothing about a NIK)
checking whether a 16-digit Indonesian identity number string is well-formed (the family this spec defines: a NIK is a 16-digit number in the shape PPRRSSDDMMYYXXXX with a DDMMYY birth date, a female plus-40 day rule, and a 33-code province table, and judging one is what this family audits)
checking whether an 8- or 9-character Chilean tax number string is well-formed (the RUT-validation family — a RUT has a mod-11 check digit that can be the letter K, and cl.rut rejects all eight NIK probes, so judging one says nothing about a NIK)
checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF has two mod-11 check digits, and judging one says nothing about a NIK)
checking whether a 14-digit Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ has a different check-digit algorithm at a different length, and judging one says nothing about a NIK)
checking whether a 10- or 11-digit German Steuernummer string is well-formed (the Steuernummer-validation family — a Steuernummer has per-state structure and no repeat rule, and de.stnr rejects all eight NIK probes, so judging one says nothing about a NIK)
checking whether a 9-digit German VAT number string is well-formed (the USt-IdNr family — a USt-IdNr has the same ISO 7064 MOD 11,10 check but a 'DE' prefix and a different length, and judging one says nothing about a NIK)
checking whether a German business identification number string is well-formed (the W-IdNr family — a W-IdNr is 'DE' + 9 digits + '-' + a 5-digit distinguishing number, and judging one says nothing about a NIK)
checking whether an 11-digit German tax number string is well-formed (the idnr family — an IdNr is an 11-digit German tax number with a repeat rule and a single ISO 7064 MOD 11,10 check digit and no date leg, and de.idnr rejects all eight NIK probes, so judging one says nothing about a NIK; the R345 family)
checking whether an 11-character Finnish personal identity code string is well-formed (the HETU-validation family — a HETU has a date leg, a century sign, an individual-number range, and a mod-31 check character, and fi.hetu rejects all eight NIK probes, so judging one says nothing about a NIK; the R346 family)
checking whether a 13-digit Korean resident registration number string is well-formed (the RRN-validation family — a RRN has a date leg, a place leg, and a single mod-11 weighted check digit, and kr.rrn rejects all eight NIK probes, so judging one says nothing about a NIK; the R347 family)
checking whether an 8-digit Indian company code string is well-formed (the EDRPOU-validation family — an EDRPOU code has a two-stage mod-11 check digit, and ua.edrpou rejects all eight NIK probes, so judging one says nothing about a NIK; the R348 family)
checking whether an 11-digit Argentine tax code string is well-formed (the CUIT-validation family — a CUIT has a mod-11 check digit under weights five, four, three, two, seven, six, five, four, three, and two, plus a type-prefix leg, and it rejects all eight NIK probes, so judging one says nothing about a NIK; the R349 family)
checking whether a 9-digit Norwegian VAT number string is well-formed (the MVA-validation family — an MVA number has a mod-11 check digit, and judging one says nothing about a NIK)
checking whether a 10-digit Danish personal number string is well-formed (the CPR-validation family — a CPR number has a mod-11 check digit and a date leg, and judging one says nothing about a NIK)
checking whether an 11-digit Norwegian account number string is well-formed (the kontonr-validation family — a kontonr has a mod-11 check digit, and judging one says nothing about a NIK)
checking whether a 9-digit Norwegian organisation number string is well-formed (the orgnr-validation family — an orgnr has a mod-11 check digit, and judging one says nothing about a NIK)
checking whether a 10-digit Turkish tax number string is well-formed (the VKN-validation family — a VKN has a mod-10 check digit, and judging one says nothing about a NIK)
checking whether a 13-digit trade item number string is well-formed (the EAN-validation family — an EAN is a GTIN with a mod-10 check digit, and ean rejects all eight NIK probes, so judging one says nothing about a NIK)
checking whether a 10- or 13-digit book number string is well-formed (the ISBN-validation family — an ISBN has a mod-10 or mod-11 check digit, and judging one says nothing about a NIK)
checking whether an 8-digit serial publication number string is well-formed (the ISSN-validation family — an ISSN has a mod-11 check digit, and judging one says nothing about a NIK)
checking whether a 16-digit researcher identifier string is well-formed (the ISNI-validation family — an ISNI has a mod-11 check digit, and judging one says nothing about a NIK)
checking whether a textual work identifier string is well-formed (the ISTC-validation family — an ISTC has a mod-11 check digit, and judging one says nothing about a NIK)
checking whether a life-science identifier string is well-formed (the LSID-validation family — an LSID is a URN with no check digit, and judging one says nothing about a NIK)
checking whether a virtual authority file identifier string is well-formed (the VIAF-validation family — a VIAF identifier has no check digit, and is_viaf is False on all eight NIK probes, so a viaf match says nothing about a NIK)
checking whether a string is a well-formed GND identifier string (the GND-validation family — is_gnd matches four of the eight NIK probes (the valid, second-valid, short, and long probes), so a gnd match says nothing about a NIK)
checking whether a research organisation identifier string is well-formed (the ROR-validation family — a ROR identifier has no check digit, and judging one says nothing about a NIK)
checking whether a research resource identifier string is well-formed (the RRID-validation family — an RRID has no check digit, and judging one says nothing about a NIK)
checking whether a Wikidata identifier string is well-formed (the Wikidata-validation family — a Wikidata Q-identifier has no check digit, and judging one says nothing about a NIK)
checking whether an OpenAlex identifier string is well-formed (the OpenAlex-validation family — an OpenAlex identifier has no check digit, and judging one says nothing about a NIK)
checking whether a HAL archive identifier string is well-formed (the HAL-validation family — a HAL identifier has no check digit, and judging one says nothing about a NIK)
checking whether an Ensembl gene identifier string is well-formed (the Ensembl-validation family — an Ensembl identifier has no check digit, and judging one says nothing about a NIK)
checking whether a uniform resource name string is well-formed (the URN-validation family — a URN has no check digit, and judging one says nothing about a NIK)
checking whether a persistent URL string is well-formed (the PURL-validation family — a PURL has no check digit, and judging one says nothing about a NIK)
checking whether a SHA-1 hash string is well-formed (the SHA1-validation family — a SHA-1 hash is 40 hex characters with no check digit, and judging one says nothing about a NIK)
checking whether a UUID string is well-formed (the UUID-validation family — a UUID has a version and variant layout with no check digit, and judging one says nothing about a NIK)
checking whether an email address string is well-formed (the email-validation family — an email address has no check digit, and judging one says nothing about a NIK)
checking whether a phone number string is well-formed (the phone-validation family — an E.164 phone number has no check digit, and judging one says nothing about a NIK)
checking whether a 6-digit UK bank sort code string is well-formed (the sort-code-validation family — a sort code is format-only with no check digit, and judging one says nothing about a NIK)
checking whether a 9-digit US bank routing number string is well-formed (the routing-number-validation family — a routing number has a mod-10 check digit, and judging one says nothing about a NIK)
checking whether an integrated circuit card identifier string is well-formed (the ICCID-validation family — an ICCID has a Luhn-algorithm check digit, and judging one says nothing about a NIK)
checking whether a 10-digit UK health service number string is well-formed (the NHS-number-validation family — an NHS number has a mod-11 check digit, and gb.nhs rejects all eight NIK probes, so judging one says nothing about a NIK)
checking whether a 13-digit Romanian personal code string is well-formed (the CNP-validation family — a CNP is a 13-digit number with a date leg, a county leg, and a check digit at the end under weights 2, 7, 9, 1, 4, 6, 3, 5, 8, 2, 7, 9, and ro.cnp rejects all eight NIK probes, so judging one says nothing about a NIK; the R362 family)
checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit French company number with a Luhn check digit, and fr.siren rejects all eight NIK probes, so judging one says nothing about a NIK)
checking whether a 14-digit French establishment identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit French establishment number with a Luhn check digit, and it rejects all eight NIK probes, so judging one says nothing about a NIK)
checking whether a 15-digit Algerian tax number string is well-formed (the Algerian-NIF-validation family — an Algerian NIF is a 15-digit tax number that can be 20 digits for branches, and dz.nif accepts only the short NIK probe, so judging one says nothing about a NIK)
checking whether a 15- or 16-digit Indonesian tax number string is well-formed (the NPWP-validation family — an NPWP is an Indonesian tax number that delegates a 16-digit non-zero-start number to the NIK judgement itself, and id.npwp accepts the valid, second-valid, all-zero, and spaced NIK probes, so judging one says nothing about a NIK on its own)
checking whether a Spanish identity document string is well-formed (the DNI-NIE-validation family — a DNI/NIE has a letter check character, and judging one says nothing about a NIK)
checking whether a Spanish company tax number string is well-formed (the CIF-validation family — a CIF has a mod-10 check digit, and judging one says nothing about a NIK)
checking whether a 16-character Italian tax code string is well-formed (the codice-fiscale-validation family — a codice fiscale has a mod-26/mod-10 check character, and judging one says nothing about a NIK)
checking whether an 11-digit Polish personal identifier string is well-formed (the PESEL-validation family — a PESEL has a date leg and a mod-10 check digit, and judging one says nothing about a NIK)
checking whether a 10-digit Polish tax identifier string is well-formed (the NIP-validation family — a NIP has a weighted mod-11 check digit, and judging one says nothing about a NIK)
checking whether a Czech birth number string is well-formed (the rodne-cislo-validation family — a rodné číslo has a date leg and a mod-11 check digit, and judging one says nothing about a NIK)
checking whether a Slovak birth number string is well-formed (the Slovak-rodne-cislo-validation family — a Slovak rodné číslo has a date leg and a mod-11 check digit, and judging one says nothing about a NIK)
checking whether a Hungarian personal identifier string is well-formed (the szemelyi-validation family — a Hungarian personal number has a mod-11 check digit, and judging one says nothing about a NIK)
checking whether a 13-digit Thai personal identification number string is well-formed (the PIN-validation family — a PIN has a check digit at the end under weights thirteen down to two, and th.pin rejects all eight NIK probes, so judging one says nothing about a NIK; the R361 family)
checking whether an 8- or 9-digit New Zealand Inland Revenue number string is well-formed (the IRD-validation family — an IRD number has a two-stage weighted mod-11 check and a range leg, and nz.ird rejects all eight NIK probes, so judging one says nothing about a NIK; the R366 family)
checking whether an 11-digit Estonian personal number string is well-formed (the IK-validation family — an IK is an 11-digit number with a sex-and-century first digit, a date leg, and a check digit at the end under a two-stage mod-11 rule, and ee.ik rejects all eight NIK probes, so judging one says nothing about a NIK; the R364 family)
checking whether a 13-digit Yugoslav master citizen number string is well-formed (the JMBG-validation family — a JMBG has the same DDMMYYYRRSSSC layout and the same weighted mod-11 check as an EMŠO, and stdnum ships no jmbg module at all, so judging one says nothing about a NIK under this audit)
checking whether a 9-digit Indonesian tax number string is well-formed (the NIF-validation family — a Indonesian NIF has a mod-11 check digit, and pt.nif rejects all eight NIK probes while judging a Indonesian tax number, so judging one says nothing about a NIK)
checking whether an 11-digit Belgian national number string is well-formed (the Belgian-national-number-validation family — a Belgian national number has a date leg and a mod-97 check, and judging one says nothing about a NIK)
checking whether a 9-digit Dutch citizen service number string is well-formed (the BSN-validation family — a BSN has a mod-11 check digit, and nl.bsn rejects all eight NIK probes, so judging one says nothing about a NIK)
checking whether a 13-digit Swiss social security number string is well-formed (the AHV-validation family — an AHV number has a mod-10 check digit, and judging one says nothing about a NIK)
checking whether a 10-digit Austrian social security number string is well-formed (the SVNR-validation family — an SVNR has a mod-11 check digit, and judging one says nothing about a NIK)
checking whether an Irish personal public service number string is well-formed (the PPSN-validation family — a PPSN has a letter check character, and judging one says nothing about a NIK)
checking whether a UK national insurance number string is well-formed (the NINO-validation family — a NINO is two letters + six digits + a letter with no check digit, and judging one says nothing about a NIK)
checking whether a 9-digit US social security number string is well-formed (the SSN-validation family — an SSN is format-only with area/group/serial rules and no check digit, and us.ssn rejects all eight NIK probes, so judging one says nothing about a NIK)
checking whether a 9-digit US employer identifier string is well-formed (the EIN-validation family — an EIN is format-only with no check digit, and us.ein rejects all eight NIK probes, so judging one says nothing about a NIK)
checking whether a 9-digit US individual taxpayer number string is well-formed (the ITIN-validation family — an ITIN is format-only with no check digit, and us.itin rejects all eight NIK probes, so judging one says nothing about a NIK)
checking whether a 9-digit Canadian social insurance number string is well-formed (the SIN-validation family — a SIN is a 9-digit number with a Luhn mod-10 check digit and a first digit that is never 0 or 8, and ca.sin rejects all eight NIK probes, so judging one says nothing about a NIK; the R355 family)
checking whether an 18-character Mexican personal code string is well-formed (the CURP-validation family — a CURP has a mod-10 check digit, and judging one says nothing about a NIK)
checking whether a 13-character Mexican tax register string is well-formed (the RFC-validation family — an RFC has a mod-11 check digit, and judging one says nothing about a NIK)
checking whether a 12-digit Japanese individual number string is well-formed (the My-Number-validation family — a My Number has a mod-11 check digit, and judging one says nothing about a NIK)
checking whether an 18-character Chinese resident identity number string is well-formed (the Chinese-resident-ID-validation family — a Chinese resident ID has a date leg and a mod-11 check character, and judging one says nothing about a NIK)
checking whether a 10-character Indian tax account number string is well-formed (the PAN-validation family — a PAN has a holder-type leg and a serial leg and no check-digit computation, and in_.pan rejects all eight NIK probes, so judging one says nothing about a NIK)
checking whether a 15-character Indian goods and services tax number string is well-formed (the GSTIN family — a GSTIN is a 15-character number whose last character is a Luhn mod-36 check digit, and in_.gstin rejects all eight NIK probes, so judging one says nothing about a NIK; the R371 family)
checking whether a 13-digit Slovenian personal number string is well-formed (the EMŠO-validation family — an EMŠO is a 13-digit number with a DDMMYYY birth date, a region code, a serial that encodes sex, and a check digit at the end under weights 7, 6, 5, 4, 3, 2, 7, 6, 5, 4, 3, 2, and si.emso rejects all eight NIK probes, so judging one says nothing about a NIK; the R365 family)
checking whether an 8- or 9-digit Australian Tax File Number string is well-formed (the TFN-validation family — a TFN is an 8- or 9-digit number whose check digit is a weighted mod-11 sum under weights 1, 4, 3, 7, 5, 8, 6, 9, 10, and au.tfn rejects all eight NIK probes, so judging one says nothing about a NIK; the R367 family)
checking whether a 13-digit South African identity number string is well-formed (the ZA IDNR family — an IDNR is a 13-digit number whose first six digits are a YYMMDD birth date, whose seventh digit encodes gender, whose eleventh digit encodes citizenship, and whose last digit is a Luhn check digit, and za.idnr rejects all eight NIK probes, so judging one says nothing about a NIK; the R368 family)
checking whether a 14-digit Egyptian national identity number string is well-formed (the Egyptian-national-ID-validation family — an Egyptian national ID has a date leg and a mod-11 check digit, and eg.tn rejects all eight NIK probes, so judging one says nothing about a NIK)
checking whether a Moroccan identity card number string is well-formed (the CIN-validation family — a CIN is format-only with no check digit, and judging one says nothing about a NIK)
checking whether an 11-digit Nigerian national identity number string is well-formed (the NIN-validation family — a NIN has a mod-11 check digit, and judging one says nothing about a NIK)
checking whether an 8-digit Kenyan identity number string is well-formed (the Kenyan-ID-validation family — a Kenyan ID is format-only with no check digit, and judging one says nothing about a NIK)
checking whether a string passes the Luhn check on its own (the luhn family — Luhn is a check-digit algorithm, not an identifier judgement, and it accepts only the all-zero NIK probe, so a bare algorithm pass says nothing about a NIK; the R350 family)
checking whether a string passes the Verhoeff check on its own (the verhoeff family — Verhoeff is a check-digit algorithm, not an identifier judgement, and it accepts only the long NIK probe, so a bare algorithm pass says nothing about a NIK; the R351 family)
checking whether a string passes the Damm check on its own (the damm family — Damm is a check-digit algorithm, not an identifier judgement, and it accepts the valid, all-zero, and bad-province NIK probes, so a bare algorithm pass says nothing about a NIK; the R352 family)
checking whether a string passes the ISO 7064 MOD 11,2 check as used inside an ISBN-10 (the isbn10-validation family — an ISBN-10 is a 10-digit book number with a mod-11 check character that can be X, the same length but a different rule from a bare MOD 11,2 judgement, and judging one says nothing about a NIK)
checking whether a string passes the ISO 7064 MOD 97,10 check as used inside an IBAN (the iban-mod-97-validation family — an IBAN rearranges the string and adds a country code and a length leg in front of the mod-97 check, so judging one says nothing about a bare NIK)
checking whether a string passes the ISO 7064 MOD 11,10 check as used inside a German USt-IdNr (the USt-IdNr family — a USt-IdNr adds a 'DE' prefix and a different length in front of the MOD 11,10 check, so judging one says nothing about a bare NIK)
checking whether a string passes the ISO 7064 MOD 11,10 check on its own (the iso7064-mod-11-10 family — MOD 11,10 accepts the valid and all-zero NIK probes, so a bare algorithm pass says nothing about a NIK; the R353 family)
looking up a cardholder's record by their card number over the network (the cardholder-record-lookup family — a registry query says the number belongs to that cardholder, not whether the string itself passes an ISO 7064 check, and it needs the network)
reading a NIK out of text or a document (the extraction family)
generating a NIK number (the generation family)
checking whether a 9-digit Canadian business number string is well-formed (the BN-validation family — a BN is a 9-digit Canadian business number with a Luhn check digit, and ca.bn rejects all eight NIK probes, so judging one says nothing about a NIK)
checking whether a 10-digit British Columbia personal health number string is well-formed (the BC-PHN-validation family — a BC PHN has a mod-11 check digit, and ca.bc_phn rejects all eight NIK probes, so judging one says nothing about a NIK)
checking whether an Indonesian VAT number string is well-formed (the VAT-validation family — the id.vat name IS the npwp module under an alias, so a vat-spelled call judges an NPWP and never a NIK, and there is no separate VAT-number route to confuse it with, and judging one says nothing about any other VAT system)
checking whether a string is a well-formed Thai postcode (the Thai-postcode family — a Thai postcode has five digits with no check digit, and judging one says nothing about a NIK)
looking up whether a NIK belongs to a person (the population-registry-lookup family — a registry query says the number belongs to that person, not whether the string itself passes a NIK shape, and it needs the network)
issuing a NIK to a person (the NIK-issuance family — issuance is a registry act, not a string judgement, and judging a string says nothing about whether a number was issued)
importing a bare nik or id package from PyPI (the bare-package family — the bare nik package exists on PyPI but is a Zettelkasten browser that never judges, and the bare id package exists on PyPI as an OIDC identity tool that never judges, so an import nik or import id call is NOT NIK evidence — the opposite of the EGN family, where the bare package IS a real judge)
checking whether a 10-digit UK taxpayer reference string is well-formed (the UTR-validation family — a UTR is a 10-digit number with a single mod-11 check digit at the front, and gb.utr rejects all eight NIK probes, so judging one says nothing about a NIK; the R359 family)
using a package whose name merely contains nik (the nik-substring family — the letters nik sit inside sputnik and beatnik with no word boundary before them, and the letters id sit inside valid and invalid and grid with no word boundary before them, and no package name containing nik judges a NIK)
checking whether a 22-digit Argentine bank account number string is well-formed (the CBU-validation family — a CBU is a 22-digit number with two mod-10 check digits, and it rejects all eight NIK probes, so judging one says nothing about a NIK; the R357 family)
```
