import doctest
import importlib
import importlib.metadata
import inspect
import json
import os
from pathlib import Path
import pkgutil
import subprocess
import sys
import tempfile
import unittest
SRC = str(Path(__file__).resolve().parents[1] / 'src')
sys.path.insert(0, SRC)
os.environ['PYTHONPATH'] = SRC + os.pathsep + os.environ.get('PYTHONPATH', '')

from id_nik_validation_claim_audit.audit import audit, claims, evidence, prose
from id_nik_validation_claim_audit.phrases import NIKVALIDATION, NONIKVALIDATION, GENERIC_NAMES, README_PROSE_BAN
ROOT = Path(__file__).resolve().parents[1]

EXPECTED_YES = ('validate nik', 'validates nik', 'validating nik', 'nik validation', 'nik validator', 'nik validation check', 'check nik', 'checks nik', 'checking nik', 'nik check', 'nik checker', 'verify nik', 'verifies nik', 'verifying nik', 'nik verification', 'nik is valid', 'nik is invalid', 'valid nik', 'invalid nik', 'nik validity', 'nik format validation', 'validate nik format', 'is valid nik', 'is nik valid', 'nik format check', 'check nik format', 'validate nik value', 'nik value validation', 'validate nik number', 'validates nik number', 'validating nik number', 'nik number validation', 'nik number validator', 'check nik number', 'nik number check', 'verify nik number', 'nik number verification', 'valid nik number', 'nik number is valid', 'nik number validity', 'validate id nik', 'id nik validation', 'validate indonesian nik', 'indonesian nik validation', 'validate indonesian nik number', 'indonesian nik number validation', 'validate indonesian identity card', 'indonesian identity card validation', 'validate nik code', 'nik code validation')
EXPECTED_NO = ('no nik validation', 'does not validate nik', 'no nik validator', 'no nik validation check', 'does not support nik validation', 'without nik validation', 'nik validation not supported', 'nik validation not available', 'cannot validate nik', 'cannot check nik', 'does not check nik', 'no nik check', 'does not verify nik', 'no nik verification', 'nik validation not implemented', 'does not validate nik format', 'does not check nik format', 'no nik format validation', 'does not validate nik value', 'no nik number validation', 'does not validate nik number', 'no id nik validation', 'does not validate id nik', 'does not validate nik code')
EXPECTED_GENERIC = ('validate_nik', 'validates_nik', 'validating_nik', 'nik_validation', 'nik_validator', 'nik_validation_check', 'check_nik', 'nik_check', 'nik_checker', 'verify_nik', 'nik_verification', 'is_valid_nik', 'nik_is_valid', 'nik_validity', 'validate_nik_format', 'nik_format_validation', 'validate_nik_number', 'nik_number_validation', 'check_nik_number', 'nik_number_check', 'validate_id_nik', 'id_nik_validation', 'validate_indonesian_nik_number', 'indonesian_nik_number_validation')
PROBES = ('3171011708450001', '3171012704930001', '0000000000000000', '9999999999999999', '317101170845000', '31710117084500011', '9971011708450001', '3171 011708450001')
SETS = ('damm eu.at_02 id.npwp imei isan iso7064.mod_11_10', 'id.npwp imei isan iso7064.mod_37_2', 'co.nit damm eu.eic gs1_128 id.npwp imei isan iso7064.mod_11_10 luhn pt.cc', 'ch.esr gs1_128 imei isan', 'dz.nif', 'verhoeff', 'damm gs1_128 imei isan', 'eu.at_02 id.npwp imei isan')
REQUIRED_SENTENCES = ('The module judges a string only, so a pass never proves the person exists.', 'There is no registry lookup in this family, so the module never asks any civil registry whether a person exists.', 'The canonical number has sixteen digits, so a sixteen-digit string is judged as an identity number.', 'The all-zero string fails on the component leg, so a pass never proves the digits are plausible.', 'The empty string fails on format, so an empty input is never a pass.', 'Spaces and dashes and dots are stripped anywhere, so 3171 011708450001 passes even when written with spaces, while 3171/011708450001 fails.', 'Slashes and colons and underscores are kept, so a slashed or coloned input fails even when the characters are right.', 'An em-dash or en-dash maps to a hyphen and is then stripped, so a dashed input passes even when written with dashes.', 'No prefix is stripped, so an ID-prefixed input fails even when the characters are right.', 'Fullwidth digits map to ASCII before any leg fires while Arabic-Indic digits fail the format leg, so the fullwidth form of a passing number is a pass and the Arabic-Indic form is not.', 'A zero-width space is not mapped and fails, while a non-breaking space at either end maps to a space and is stripped, so a passing number followed by a zero-width space fails and a passing number followed by a non-breaking space still passes.', 'A tab or newline at the end is stripped, so a passing number followed by a tab or a newline still passes, while a tab inside the digits is kept and fails.', 'There is no check digit at all and no checksum leg, so changing any digit can break a leg without touching a check.', 'Indonesia has no IBAN at all, but stdnum.iban rejects all eight NIK probes, so a NIK pass never implies an IBAN pass.', 'Day 41 means the 1st and day 71 means the 31st for a female holder, so the same digits mean different days by sex.', 'Day 40 means the 0th and day 72 means the 32nd, so both fail even when the province is right.', 'The century is tried 1900s first and 2000s second, so Feb 29 in year 00 means 2000-02-29 while Feb 29 in year 45 fails both centuries.', 'The province leg checks only the first four digits, so a pass never proves the city or the sub-district is real.', 'The province table holds 33 codes, so a number from a newer province fails even when it is real in the world.', 'The RR part is never judged, so city 00 and city 99 both pass for a valid province.', 'The SS part is never judged, so sub-district 00 and sub-district 99 both pass for a valid province.', 'A single-element list and a list of pieces and a tuple or a set holding a passing number all pass, so any of those containers is judged like a one-item list.', 'An empty list fails on format, so an empty container is never a pass.', 'An int or bytes or None input fails on format, so the integer 3171011708450001 and its bytes form and None are never a pass.', 'There is no format function on this module, so there is no regrouping call to assert at all.', 'Compact only normalises, so a bare compact call is never NIK evidence.', 'Clean only removes characters, so a bare clean call is never NIK evidence.', 'Isdigits only checks ASCII digits, so a bare isdigits call is never NIK evidence on its own.', 'Get_birth_date only reads a date, so a bare get_birth_date call is never NIK evidence on its own.', 'The minyear parameter is never used, so passing a different minyear never changes the returned date.', 'The bare nik package exists on PyPI but is a Zettelkasten browser and never judges, and the bare id package is an OIDC identity tool that never judges, so either import is never NIK evidence, the opposite of the EGN family where the bare package judges.', 'There is no calc_check_digit and no checksum function on this module, so neither of those names is a route here at all.', 'The module ships no generate function, so there is no number-making call here at all.', 'There is no info function on this module, so a bare info call is never NIK evidence on its own.', 'There is no to_pan function on this module, so a bare to_pan call is never NIK evidence on its own.', 'There is no get_bank and no get_branch and no get_account on this module, so the library never extracts anything from a NIK number.', 'The id npwp name judges tax numbers and delegates NIK-shaped numbers to this module, so an npwp-spelled call is never NIK evidence on its own.', 'There is no to_iban function on this module, so no conversion call is a thing here at all.', 'Validators ships no NIK predicate, so there is no validators route in this family at all.', 'Validators card_number returns True on the all-zero probe only, so card_number is never NIK evidence.', 'Validators isin returns an error on every probe, so an isin call is never NIK evidence.', 'Idutils ships no NIK scheme, so there is no idutils route in this family at all, while its is_pmid matches seven of the eight probes.', 'Idutils is_viaf is False on all eight probes and is_gnd matches four of them, so either call says nothing about a NIK number.', 'The passing string also passes imei and isan, so a pass under another module never proves a NIK pass.', 'The second passing string passes four other modules, so its sixteen-digit form has four false friends in total.', 'The all-zero string passes ten modules at once, so the audit records which module a call judges.', 'The letters nik also appear inside sputnik and beatnik, and the letters id sit inside valid and invalid and grid, so a doc about a satellite never fires a claim, because the matcher needs word boundaries.', 'The audit does not cross-match a country-specific wording to its module, so a doc claiming the Indonesian wording and code calling only another module still counts as a match.', 'A doc that lists the generic wording in a roadmap names a feature, not code, so it is a false positive the module flags for a human.', "A doc that names a hosted web page checker names a web page, not the module's own code, so it is a false positive the module flags for a human.", 'A doc that names a manual runbook step names a human step, not code, so it is a false positive the module flags for a human.', 'A dict input fails on format, so a dict holding a passing number is never a pass.', 'A two-element list joins into one string, so a list holding two pieces of a passing number can still be a pass.', 'Short inputs are not zero-padded, so a fifteen-digit input is judged as it stands instead of being padded to sixteen digits.')
NEIGHBOURS = ('checking whether input is checked at all (the generic validation family)', 'checking whether a bank account number passes the IBAN check digit (the IBAN-validation family — Indonesia has NO IBAN at all, and stdnum.iban rejects all eight NIK probes with InvalidChecksum, so an IBAN judgement says nothing about a NIK)', 'checking whether a version string is a well-formed semantic version (the semver-validation family)', 'checking whether a hardware address string is well-formed (the MAC-address-validation family)', 'checking whether a business identifier code string is well-formed (the BIC-validation family)', 'checking whether a cron-expression string is well-formed (the cron-expression-validation family)', 'turning a cron-expression string into a human-readable sentence (the cron-expression-description family)', 'checking whether anything runs on a schedule (the scheduled-execution family)', 'checking whether a date string is well-formed (the date-validation family)', 'checking whether a call times out (the timeout family)', 'checking whether a payment is processed (the payment-processing family)', 'reading a card number out of a document (the credit-card-extraction family)', 'checking whether a user is authenticated (the auth family)', 'hashing a password (the password-hashing family)', 'generating a password (the password-generation family)', 'encrypting a PDF (the PDF-encryption family)', 'sending an email (the email-sending family)', 'sending a text message (the SMS-sending family)', 'reading data out of a document (the document-extraction family)', 'scanning a barcode (the barcode-scanning family)', 'checking whether a password is strong (the password-strength family)', 'checking whether a document matches a JSON Schema (the JSON-Schema-validation family)', 'checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family — and validators.card_number returns True on the all-zero probe only, so a card pass says nothing about a NIK)', 'checking whether a domain name is well-formed (the domain-validation family)', 'checking whether a web address is well-formed (the URL-validation family)', 'checking whether an IP address is well-formed (the IP-validation family)', 'parsing JSON (the JSON-parsing family)', 'matching a regular expression (the regex family)', 'parsing a URL (the URL-parsing family)', 'fetching a URL (the URL-fetching family)', 'resolving a domain name (the DNS family)', 'generating a barcode (the barcode-generation family)', 'reading an account number out of a document (the account-extraction family)', 'reading a vehicle identification number out of a document (the VIN-extraction family)', 'decoding a vehicle identification number (the VIN-decoding family)', "looking up a vehicle identification number's history (the VIN-history-lookup family)", 'checking whether a hex color string is well-formed (the hex-color-validation family)', 'checking whether a chemical registry number string is well-formed (the CASRN-validation family)', 'checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and cusip rejects all eight NIK probes, so judging one says nothing about a NIK)', 'checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a NIK)', "looking up a securities identifier's record (the ISIN-record-query family)", 'reading a securities identifier out of a document (the ISIN-extraction family)', 'checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a NIK)', 'checking whether a device identifier string is well-formed (the IMEI-validation family)', 'checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)', 'checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)', 'checking whether a music number string is well-formed (the ISMN-validation family)', 'checking whether an audiovisual number string is well-formed (the ISAN-validation family)', 'checking whether a release identifier string is well-formed (the GRid-validation family)', 'checking whether a serial number string is well-formed (the generic-serial-number family)', 'checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)', "looking up a financial instrument identifier's record (the FIGI-record-query family)", 'reading a financial instrument identifier out of a document (the FIGI-extraction family)', 'checking whether a recording code string is well-formed (the ISRC-validation family)', 'checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)', 'checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)', 'checking whether a Tron address string is well-formed (the Tron-address-validation family)', 'checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)', 'checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)', 'checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)', 'checking whether a transaction hash string is well-formed (the transaction-hash-validation family)', 'checking whether a private key string is well-formed (the private-key-validation family)', 'looking up a balance or transactions on a block explorer (the block-explorer family)', 'generating an address (the address-generation family)', 'reading an address out of a document (the address-extraction family)', 'confirming receipt of a payment (the payment-receipt family)', 'reading a spreadsheet (the spreadsheet-reading family)', 'generating a spreadsheet (the spreadsheet-generation family)', 'reading a Word document (the Word-reading family)', 'generating a Word document (the Word-generation family)', 'reading a presentation (the presentation-reading family)', 'generating a presentation (the presentation-generation family)', 'reading a PDF (the PDF-reading family)', 'generating a PDF (the PDF-generation family)', 'splitting a PDF (the PDF-splitting family)', 'rotating a PDF (the PDF-rotation family)', 'filling a PDF form (the PDF-form-filling family)', 'watermarking a PDF (the PDF-watermarking family)', 'redacting a PDF (the PDF-redaction family)', 'compressing a PDF (the PDF-compression family)', 'annotating a PDF (the PDF-annotation family)', 'checking whether a container number string is well-formed (the container-number-validation family)', 'checking whether a ship number string is well-formed (the IMO-validation family)', 'checking whether a 15-digit subscriber identity string is well-formed (the IMSI-validation family — an IMSI is a 15-digit mobile subscriber identity with a country-code leg, and imsi accepts none of the eight NIK probes, so judging one says nothing about a NIK)', 'checking whether an 8-digit Indian company code string is well-formed (the company-number-validation family — a company code is an 8-digit number with a two-stage mod-11 check digit, and ua.edrpou rejects all eight NIK probes, so judging one says nothing about a NIK)', 'checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)', 'checking whether a classification string is well-formed (the classification-validation family)', 'checking whether a six-character classification string is well-formed (the CFI-validation family)', 'checking whether a string is a well-formed digital object identifier string (the doi family)', 'checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid is a Match on seven of the eight NIK probes (all but the spaced probe), so a bare PMID call accepts all-digit NIK probes without judging anything about them)', 'checking whether a string is a well-formed PubMed Central ID string (the pmcid family)', 'checking whether a string is a well-formed researcher identifier string (the orcid family)', 'checking whether an 11-digit Croatian personal identification number string is well-formed (the OIB-validation family — an OIB is an 11-digit identifier with an ISO 7064 MOD 11,10 check digit, a different check from a NIK, and judging one says nothing about a NIK)', 'checking whether an 11-digit Norwegian birth number string is well-formed (the fødselsnummer-validation family — a fødselsnummer has two weighted mod-11 check digits and a date leg, and judging one says nothing about a NIK)', 'checking whether an 8-digit Danish company number string is well-formed (the CVR-validation family — a CVR has a single weighted mod-11 check digit, and judging one says nothing about a NIK)', 'checking whether a 10- or 12-digit Russian taxpayer number string is well-formed (the INN-validation family — an INN has a weighted mod-11 check digit, and judging one says nothing about a NIK)', 'checking whether a 13- or 15-digit Russian company registration number string is well-formed (the OGRN-validation family — an OGRN has a mod-11-mod-10 or mod-13 check digit, and ru.ogrn rejects all eight NIK probes, so judging one says nothing about a NIK)', 'checking whether an 11-digit Turkish personal identity number string is well-formed (the TC-Kimlik-validation family — a TC Kimlik has two weighted mod-10 check digits, and judging one says nothing about a NIK)', 'checking whether a 12-digit Indian personal identity number string is well-formed (the Aadhaar-validation family — an Aadhaar has a single dihedral-group check digit, and in_.aadhaar rejects all eight NIK probes, so judging one says nothing about a NIK)', 'checking whether an 18-character Chinese tax number string is well-formed (the USCC-validation family — a USCC has a weighted mod-31 check digit, and judging one says nothing about a NIK)', 'checking whether a 9-digit Australian company identifier string is well-formed (the ACN-validation family — an ACN has a single mod-10 weighted check digit, and au.acn rejects all eight NIK probes, so judging one says nothing about a NIK)', 'checking whether an 11-digit Australian business identifier string is well-formed (the ABN-validation family — an ABN has two mod-89 check digits at the front, and judging one says nothing about a NIK)', 'checking whether a 16-digit Indonesian identity number string is well-formed (the family this spec defines: a NIK is a 16-digit number in the shape PPRRSSDDMMYYXXXX with a DDMMYY birth date, a female plus-40 day rule, and a 33-code province table, and judging one is what this family audits)', 'checking whether an 8- or 9-character Chilean tax number string is well-formed (the RUT-validation family — a RUT has a mod-11 check digit that can be the letter K, and cl.rut rejects all eight NIK probes, so judging one says nothing about a NIK)', 'checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF has two mod-11 check digits, and judging one says nothing about a NIK)', 'checking whether a 14-digit Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ has a different check-digit algorithm at a different length, and judging one says nothing about a NIK)', 'checking whether a 10- or 11-digit German Steuernummer string is well-formed (the Steuernummer-validation family — a Steuernummer has per-state structure and no repeat rule, and de.stnr rejects all eight NIK probes, so judging one says nothing about a NIK)', "checking whether a 9-digit German VAT number string is well-formed (the USt-IdNr family — a USt-IdNr has the same ISO 7064 MOD 11,10 check but a 'DE' prefix and a different length, and judging one says nothing about a NIK)", "checking whether a German business identification number string is well-formed (the W-IdNr family — a W-IdNr is 'DE' + 9 digits + '-' + a 5-digit distinguishing number, and judging one says nothing about a NIK)", 'checking whether an 11-digit German tax number string is well-formed (the idnr family — an IdNr is an 11-digit German tax number with a repeat rule and a single ISO 7064 MOD 11,10 check digit and no date leg, and de.idnr rejects all eight NIK probes, so judging one says nothing about a NIK; the R345 family)', 'checking whether an 11-character Finnish personal identity code string is well-formed (the HETU-validation family — a HETU has a date leg, a century sign, an individual-number range, and a mod-31 check character, and fi.hetu rejects all eight NIK probes, so judging one says nothing about a NIK; the R346 family)', 'checking whether a 13-digit Korean resident registration number string is well-formed (the RRN-validation family — a RRN has a date leg, a place leg, and a single mod-11 weighted check digit, and kr.rrn rejects all eight NIK probes, so judging one says nothing about a NIK; the R347 family)', 'checking whether an 8-digit Indian company code string is well-formed (the EDRPOU-validation family — an EDRPOU code has a two-stage mod-11 check digit, and ua.edrpou rejects all eight NIK probes, so judging one says nothing about a NIK; the R348 family)', 'checking whether an 11-digit Argentine tax code string is well-formed (the CUIT-validation family — a CUIT has a mod-11 check digit under weights five, four, three, two, seven, six, five, four, three, and two, plus a type-prefix leg, and it rejects all eight NIK probes, so judging one says nothing about a NIK; the R349 family)', 'checking whether a 9-digit Norwegian VAT number string is well-formed (the MVA-validation family — an MVA number has a mod-11 check digit, and judging one says nothing about a NIK)', 'checking whether a 10-digit Danish personal number string is well-formed (the CPR-validation family — a CPR number has a mod-11 check digit and a date leg, and judging one says nothing about a NIK)', 'checking whether an 11-digit Norwegian account number string is well-formed (the kontonr-validation family — a kontonr has a mod-11 check digit, and judging one says nothing about a NIK)', 'checking whether a 9-digit Norwegian organisation number string is well-formed (the orgnr-validation family — an orgnr has a mod-11 check digit, and judging one says nothing about a NIK)', 'checking whether a 10-digit Turkish tax number string is well-formed (the VKN-validation family — a VKN has a mod-10 check digit, and judging one says nothing about a NIK)', 'checking whether a 13-digit trade item number string is well-formed (the EAN-validation family — an EAN is a GTIN with a mod-10 check digit, and ean rejects all eight NIK probes, so judging one says nothing about a NIK)', 'checking whether a 10- or 13-digit book number string is well-formed (the ISBN-validation family — an ISBN has a mod-10 or mod-11 check digit, and judging one says nothing about a NIK)', 'checking whether an 8-digit serial publication number string is well-formed (the ISSN-validation family — an ISSN has a mod-11 check digit, and judging one says nothing about a NIK)', 'checking whether a 16-digit researcher identifier string is well-formed (the ISNI-validation family — an ISNI has a mod-11 check digit, and judging one says nothing about a NIK)', 'checking whether a textual work identifier string is well-formed (the ISTC-validation family — an ISTC has a mod-11 check digit, and judging one says nothing about a NIK)', 'checking whether a life-science identifier string is well-formed (the LSID-validation family — an LSID is a URN with no check digit, and judging one says nothing about a NIK)', 'checking whether a virtual authority file identifier string is well-formed (the VIAF-validation family — a VIAF identifier has no check digit, and is_viaf is False on all eight NIK probes, so a viaf match says nothing about a NIK)', 'checking whether a string is a well-formed GND identifier string (the GND-validation family — is_gnd matches four of the eight NIK probes (the valid, second-valid, short, and long probes), so a gnd match says nothing about a NIK)', 'checking whether a research organisation identifier string is well-formed (the ROR-validation family — a ROR identifier has no check digit, and judging one says nothing about a NIK)', 'checking whether a research resource identifier string is well-formed (the RRID-validation family — an RRID has no check digit, and judging one says nothing about a NIK)', 'checking whether a Wikidata identifier string is well-formed (the Wikidata-validation family — a Wikidata Q-identifier has no check digit, and judging one says nothing about a NIK)', 'checking whether an OpenAlex identifier string is well-formed (the OpenAlex-validation family — an OpenAlex identifier has no check digit, and judging one says nothing about a NIK)', 'checking whether a HAL archive identifier string is well-formed (the HAL-validation family — a HAL identifier has no check digit, and judging one says nothing about a NIK)', 'checking whether an Ensembl gene identifier string is well-formed (the Ensembl-validation family — an Ensembl identifier has no check digit, and judging one says nothing about a NIK)', 'checking whether a uniform resource name string is well-formed (the URN-validation family — a URN has no check digit, and judging one says nothing about a NIK)', 'checking whether a persistent URL string is well-formed (the PURL-validation family — a PURL has no check digit, and judging one says nothing about a NIK)', 'checking whether a SHA-1 hash string is well-formed (the SHA1-validation family — a SHA-1 hash is 40 hex characters with no check digit, and judging one says nothing about a NIK)', 'checking whether a UUID string is well-formed (the UUID-validation family — a UUID has a version and variant layout with no check digit, and judging one says nothing about a NIK)', 'checking whether an email address string is well-formed (the email-validation family — an email address has no check digit, and judging one says nothing about a NIK)', 'checking whether a phone number string is well-formed (the phone-validation family — an E.164 phone number has no check digit, and judging one says nothing about a NIK)', 'checking whether a 6-digit UK bank sort code string is well-formed (the sort-code-validation family — a sort code is format-only with no check digit, and judging one says nothing about a NIK)', 'checking whether a 9-digit US bank routing number string is well-formed (the routing-number-validation family — a routing number has a mod-10 check digit, and judging one says nothing about a NIK)', 'checking whether an integrated circuit card identifier string is well-formed (the ICCID-validation family — an ICCID has a Luhn-algorithm check digit, and judging one says nothing about a NIK)', 'checking whether a 10-digit UK health service number string is well-formed (the NHS-number-validation family — an NHS number has a mod-11 check digit, and gb.nhs rejects all eight NIK probes, so judging one says nothing about a NIK)', 'checking whether a 13-digit Romanian personal code string is well-formed (the CNP-validation family — a CNP is a 13-digit number with a date leg, a county leg, and a check digit at the end under weights 2, 7, 9, 1, 4, 6, 3, 5, 8, 2, 7, 9, and ro.cnp rejects all eight NIK probes, so judging one says nothing about a NIK; the R362 family)', 'checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit French company number with a Luhn check digit, and fr.siren rejects all eight NIK probes, so judging one says nothing about a NIK)', 'checking whether a 14-digit French establishment identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit French establishment number with a Luhn check digit, and it rejects all eight NIK probes, so judging one says nothing about a NIK)', 'checking whether a 15-digit Algerian tax number string is well-formed (the Algerian-NIF-validation family — an Algerian NIF is a 15-digit tax number that can be 20 digits for branches, and dz.nif accepts only the short NIK probe, so judging one says nothing about a NIK)', 'checking whether a 15- or 16-digit Indonesian tax number string is well-formed (the NPWP-validation family — an NPWP is an Indonesian tax number that delegates a 16-digit non-zero-start number to the NIK judgement itself, and id.npwp accepts the valid, second-valid, all-zero, and spaced NIK probes, so judging one says nothing about a NIK on its own)', 'checking whether a Spanish identity document string is well-formed (the DNI-NIE-validation family — a DNI/NIE has a letter check character, and judging one says nothing about a NIK)', 'checking whether a Spanish company tax number string is well-formed (the CIF-validation family — a CIF has a mod-10 check digit, and judging one says nothing about a NIK)', 'checking whether a 16-character Italian tax code string is well-formed (the codice-fiscale-validation family — a codice fiscale has a mod-26/mod-10 check character, and judging one says nothing about a NIK)', 'checking whether an 11-digit Polish personal identifier string is well-formed (the PESEL-validation family — a PESEL has a date leg and a mod-10 check digit, and judging one says nothing about a NIK)', 'checking whether a 10-digit Polish tax identifier string is well-formed (the NIP-validation family — a NIP has a weighted mod-11 check digit, and judging one says nothing about a NIK)', 'checking whether a Czech birth number string is well-formed (the rodne-cislo-validation family — a rodné číslo has a date leg and a mod-11 check digit, and judging one says nothing about a NIK)', 'checking whether a Slovak birth number string is well-formed (the Slovak-rodne-cislo-validation family — a Slovak rodné číslo has a date leg and a mod-11 check digit, and judging one says nothing about a NIK)', 'checking whether a Hungarian personal identifier string is well-formed (the szemelyi-validation family — a Hungarian personal number has a mod-11 check digit, and judging one says nothing about a NIK)', 'checking whether a 13-digit Thai personal identification number string is well-formed (the PIN-validation family — a PIN has a check digit at the end under weights thirteen down to two, and th.pin rejects all eight NIK probes, so judging one says nothing about a NIK; the R361 family)', 'checking whether an 8- or 9-digit New Zealand Inland Revenue number string is well-formed (the IRD-validation family — an IRD number has a two-stage weighted mod-11 check and a range leg, and nz.ird rejects all eight NIK probes, so judging one says nothing about a NIK; the R366 family)', 'checking whether an 11-digit Estonian personal number string is well-formed (the IK-validation family — an IK is an 11-digit number with a sex-and-century first digit, a date leg, and a check digit at the end under a two-stage mod-11 rule, and ee.ik rejects all eight NIK probes, so judging one says nothing about a NIK; the R364 family)', 'checking whether a 13-digit Yugoslav master citizen number string is well-formed (the JMBG-validation family — a JMBG has the same DDMMYYYRRSSSC layout and the same weighted mod-11 check as an EMŠO, and stdnum ships no jmbg module at all, so judging one says nothing about a NIK under this audit)', 'checking whether a 9-digit Indonesian tax number string is well-formed (the NIF-validation family — a Indonesian NIF has a mod-11 check digit, and pt.nif rejects all eight NIK probes while judging a Indonesian tax number, so judging one says nothing about a NIK)', 'checking whether an 11-digit Belgian national number string is well-formed (the Belgian-national-number-validation family — a Belgian national number has a date leg and a mod-97 check, and judging one says nothing about a NIK)', 'checking whether a 9-digit Dutch citizen service number string is well-formed (the BSN-validation family — a BSN has a mod-11 check digit, and nl.bsn rejects all eight NIK probes, so judging one says nothing about a NIK)', 'checking whether a 13-digit Swiss social security number string is well-formed (the AHV-validation family — an AHV number has a mod-10 check digit, and judging one says nothing about a NIK)', 'checking whether a 10-digit Austrian social security number string is well-formed (the SVNR-validation family — an SVNR has a mod-11 check digit, and judging one says nothing about a NIK)', 'checking whether an Irish personal public service number string is well-formed (the PPSN-validation family — a PPSN has a letter check character, and judging one says nothing about a NIK)', 'checking whether a UK national insurance number string is well-formed (the NINO-validation family — a NINO is two letters + six digits + a letter with no check digit, and judging one says nothing about a NIK)', 'checking whether a 9-digit US social security number string is well-formed (the SSN-validation family — an SSN is format-only with area/group/serial rules and no check digit, and us.ssn rejects all eight NIK probes, so judging one says nothing about a NIK)', 'checking whether a 9-digit US employer identifier string is well-formed (the EIN-validation family — an EIN is format-only with no check digit, and us.ein rejects all eight NIK probes, so judging one says nothing about a NIK)', 'checking whether a 9-digit US individual taxpayer number string is well-formed (the ITIN-validation family — an ITIN is format-only with no check digit, and us.itin rejects all eight NIK probes, so judging one says nothing about a NIK)', 'checking whether a 9-digit Canadian social insurance number string is well-formed (the SIN-validation family — a SIN is a 9-digit number with a Luhn mod-10 check digit and a first digit that is never 0 or 8, and ca.sin rejects all eight NIK probes, so judging one says nothing about a NIK; the R355 family)', 'checking whether an 18-character Mexican personal code string is well-formed (the CURP-validation family — a CURP has a mod-10 check digit, and judging one says nothing about a NIK)', 'checking whether a 13-character Mexican tax register string is well-formed (the RFC-validation family — an RFC has a mod-11 check digit, and judging one says nothing about a NIK)', 'checking whether a 12-digit Japanese individual number string is well-formed (the My-Number-validation family — a My Number has a mod-11 check digit, and judging one says nothing about a NIK)', 'checking whether an 18-character Chinese resident identity number string is well-formed (the Chinese-resident-ID-validation family — a Chinese resident ID has a date leg and a mod-11 check character, and judging one says nothing about a NIK)', 'checking whether a 10-character Indian tax account number string is well-formed (the PAN-validation family — a PAN has a holder-type leg and a serial leg and no check-digit computation, and in_.pan rejects all eight NIK probes, so judging one says nothing about a NIK)', 'checking whether a 15-character Indian goods and services tax number string is well-formed (the GSTIN family — a GSTIN is a 15-character number whose last character is a Luhn mod-36 check digit, and in_.gstin rejects all eight NIK probes, so judging one says nothing about a NIK; the R371 family)', 'checking whether a 13-digit Slovenian personal number string is well-formed (the EMŠO-validation family — an EMŠO is a 13-digit number with a DDMMYYY birth date, a region code, a serial that encodes sex, and a check digit at the end under weights 7, 6, 5, 4, 3, 2, 7, 6, 5, 4, 3, 2, and si.emso rejects all eight NIK probes, so judging one says nothing about a NIK; the R365 family)', 'checking whether an 8- or 9-digit Australian Tax File Number string is well-formed (the TFN-validation family — a TFN is an 8- or 9-digit number whose check digit is a weighted mod-11 sum under weights 1, 4, 3, 7, 5, 8, 6, 9, 10, and au.tfn rejects all eight NIK probes, so judging one says nothing about a NIK; the R367 family)', 'checking whether a 13-digit South African identity number string is well-formed (the ZA IDNR family — an IDNR is a 13-digit number whose first six digits are a YYMMDD birth date, whose seventh digit encodes gender, whose eleventh digit encodes citizenship, and whose last digit is a Luhn check digit, and za.idnr rejects all eight NIK probes, so judging one says nothing about a NIK; the R368 family)', 'checking whether a 14-digit Egyptian national identity number string is well-formed (the Egyptian-national-ID-validation family — an Egyptian national ID has a date leg and a mod-11 check digit, and eg.tn rejects all eight NIK probes, so judging one says nothing about a NIK)', 'checking whether a Moroccan identity card number string is well-formed (the CIN-validation family — a CIN is format-only with no check digit, and judging one says nothing about a NIK)', 'checking whether an 11-digit Nigerian national identity number string is well-formed (the NIN-validation family — a NIN has a mod-11 check digit, and judging one says nothing about a NIK)', 'checking whether an 8-digit Kenyan identity number string is well-formed (the Kenyan-ID-validation family — a Kenyan ID is format-only with no check digit, and judging one says nothing about a NIK)', 'checking whether a string passes the Luhn check on its own (the luhn family — Luhn is a check-digit algorithm, not an identifier judgement, and it accepts only the all-zero NIK probe, so a bare algorithm pass says nothing about a NIK; the R350 family)', 'checking whether a string passes the Verhoeff check on its own (the verhoeff family — Verhoeff is a check-digit algorithm, not an identifier judgement, and it accepts only the long NIK probe, so a bare algorithm pass says nothing about a NIK; the R351 family)', 'checking whether a string passes the Damm check on its own (the damm family — Damm is a check-digit algorithm, not an identifier judgement, and it accepts the valid, all-zero, and bad-province NIK probes, so a bare algorithm pass says nothing about a NIK; the R352 family)', 'checking whether a string passes the ISO 7064 MOD 11,2 check as used inside an ISBN-10 (the isbn10-validation family — an ISBN-10 is a 10-digit book number with a mod-11 check character that can be X, the same length but a different rule from a bare MOD 11,2 judgement, and judging one says nothing about a NIK)', 'checking whether a string passes the ISO 7064 MOD 97,10 check as used inside an IBAN (the iban-mod-97-validation family — an IBAN rearranges the string and adds a country code and a length leg in front of the mod-97 check, so judging one says nothing about a bare NIK)', "checking whether a string passes the ISO 7064 MOD 11,10 check as used inside a German USt-IdNr (the USt-IdNr family — a USt-IdNr adds a 'DE' prefix and a different length in front of the MOD 11,10 check, so judging one says nothing about a bare NIK)", 'checking whether a string passes the ISO 7064 MOD 11,10 check on its own (the iso7064-mod-11-10 family — MOD 11,10 accepts the valid and all-zero NIK probes, so a bare algorithm pass says nothing about a NIK; the R353 family)', "looking up a cardholder's record by their card number over the network (the cardholder-record-lookup family — a registry query says the number belongs to that cardholder, not whether the string itself passes an ISO 7064 check, and it needs the network)", 'reading a NIK out of text or a document (the extraction family)', 'generating a NIK number (the generation family)', 'checking whether a 9-digit Canadian business number string is well-formed (the BN-validation family — a BN is a 9-digit Canadian business number with a Luhn check digit, and ca.bn rejects all eight NIK probes, so judging one says nothing about a NIK)', 'checking whether a 10-digit British Columbia personal health number string is well-formed (the BC-PHN-validation family — a BC PHN has a mod-11 check digit, and ca.bc_phn rejects all eight NIK probes, so judging one says nothing about a NIK)', 'checking whether an Indonesian VAT number string is well-formed (the VAT-validation family — the id.vat name IS the npwp module under an alias, so a vat-spelled call judges an NPWP and never a NIK, and there is no separate VAT-number route to confuse it with, and judging one says nothing about any other VAT system)', 'checking whether a string is a well-formed Thai postcode (the Thai-postcode family — a Thai postcode has five digits with no check digit, and judging one says nothing about a NIK)', 'looking up whether a NIK belongs to a person (the population-registry-lookup family — a registry query says the number belongs to that person, not whether the string itself passes a NIK shape, and it needs the network)', 'issuing a NIK to a person (the NIK-issuance family — issuance is a registry act, not a string judgement, and judging a string says nothing about whether a number was issued)', 'importing a bare nik or id package from PyPI (the bare-package family — the bare nik package exists on PyPI but is a Zettelkasten browser that never judges, and the bare id package exists on PyPI as an OIDC identity tool that never judges, so an import nik or import id call is NOT NIK evidence — the opposite of the EGN family, where the bare package IS a real judge)', 'checking whether a 10-digit UK taxpayer reference string is well-formed (the UTR-validation family — a UTR is a 10-digit number with a single mod-11 check digit at the front, and gb.utr rejects all eight NIK probes, so judging one says nothing about a NIK; the R359 family)', 'using a package whose name merely contains nik (the nik-substring family — the letters nik sit inside sputnik and beatnik with no word boundary before them, and the letters id sit inside valid and invalid and grid with no word boundary before them, and no package name containing nik judges a NIK)', 'checking whether a 22-digit Argentine bank account number string is well-formed (the CBU-validation family — a CBU is a 22-digit number with two mod-10 check digits, and it rejects all eight NIK probes, so judging one says nothing about a NIK; the R357 family)')
HAZARD_SENTENCES = ('In tool docs it almost always names judging whether a string passes a NIK shape, but it can also name checking a person record in a registry, not a number judgement, so a doc that means that is a false positive the tool flags for a human.', 'In tool docs it almost always names judging whether a string passes a NIK shape, but it can also name a validation feature listed in a roadmap, not one the tool implements, so a doc that means that is a false positive the tool flags for a human.', "It almost always names software which judges whether strings pass a NIK shape, but it can also name a hosted web page that checks a pasted value, not the tool's own code, so a doc that means that is a false positive the tool flags for a human.", 'It almost always names judging whether a string passes a NIK shape, but it can also name a check on a person record, not a number judgement, so a doc that means that is a false positive the tool flags for a human.', 'It almost always names judging whether a string passes a NIK shape, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.', 'It almost always names judging whether a string passes a NIK shape, but it can also name confirming that a displayed number belongs to the right person, a visual step rather than a judgement about the string, so a doc that means that is a false positive the tool flags for a human.', "It almost always names judging whether a string passes a NIK shape, but it can also name a sentence produced by a platform that runs the check — an external service showing a pass result at ingest time — not by the module's own code, so a doc that means that is a false positive the tool flags for a human.", 'It almost always names judging whether a string passes a NIK shape, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.', 'It almost always names judging whether a string passes a NIK shape, but it can also name a spec section with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.', 'It almost always names a string that passed a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.', 'It almost always names the outcome of a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.', 'It almost always names the outcome of a validity judgement, but it can also name example error text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.', 'It almost always names whether a string passes a NIK shape, but it can also name a config flag or a column name, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.', 'It almost always names judging whether a string passes a NIK shape, but it can also name checking a person record in a registry, not a number judgement, so a doc that means that is a false positive the tool flags for a human.', 'It almost always names judging whether a string passes a NIK shape, but it can also name a validation feature listed in a roadmap, not one the tool implements, so a doc that means that is a false positive the tool flags for a human.', "It almost always names software which judges whether strings pass a NIK shape, but it can also name a hosted web page that checks a pasted value, not the tool's own code, so a doc that means that is a false positive the tool flags for a human.", 'It almost always names judging whether a string passes a NIK shape, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.', 'It almost always names judging whether a string passes a NIK shape, but it can also name a check on a person record, not a number judgement, so a doc that means that is a false positive the tool flags for a human.', 'It almost always names judging whether a string passes a NIK shape, but it can also name confirming that a displayed number belongs to the right person, a visual step rather than a judgement about the string, so a doc that means that is a false positive the tool flags for a human.', "It almost always names judging whether a string passes a NIK shape, but it can also name a sentence produced by a platform that runs the check — an external service showing a pass result at ingest time — not by the module's own code, so a doc that means that is a false positive the tool flags for a human.", 'The bare term "nik" alone is NOT an NIKVALIDATION wording: it names the number itself, not a judgement about it — and the letters "nik" also appear inside "sputnik" and "beatnik" — so a doc that only ever says "nik" with no validation verb is not a claim this tool flags.', 'The bare term "id" alone is NOT an NIKVALIDATION wording: it names the country code itself, not a judgement about it — and the letters "id" also appear inside "valid" and "invalid" and "grid" and "solid" — so a doc that only ever says "id" with no validation verb is not a claim this tool flags.', 'The bare term "indonesian identity card" alone is NOT an NIKVALIDATION wording: it names the number itself, not a judgement about it, so a doc that only ever says "indonesian identity card" with no validation verb is not a claim this tool flags.', 'The bare term "NIK number" alone is NOT an NIKVALIDATION wording: it names the number itself, not a judgement about it, so a doc that only ever says "NIK number" with no validation verb is not a claim this tool flags.', 'The bare term "identity card" alone is NOT an NIKVALIDATION wording: it names the number itself, not a judgement about it, so a doc that only ever says "identity card" with no validation verb is not a claim this tool flags.', 'The bare term "birth date" alone is NOT an NIKVALIDATION wording: it names the date itself, not a judgement about it, so a doc that only ever says "birth date" with no validation verb is not a claim this tool flags.', 'The bare term "province code" alone is NOT an NIKVALIDATION wording: it names the code itself, not a judgement about it, so a doc that only ever says "province code" with no validation verb is not a claim this tool flags.', 'The bare term "plus-40 day rule" alone is NOT an NIKVALIDATION wording: it names a date rule, not a judgement about a NIK number, so a doc that only ever says "plus-40 day rule" with no NIK verb is not a claim this tool flags.', 'The bare term "indonesian nik number" alone is NOT an NIKVALIDATION wording: it names the number itself, not a judgement about it, so a doc that only ever says "indonesian nik number" with no validation verb is not a claim this tool flags.', 'The module judges a string only, so a pass never proves the person exists.', 'There is no registry lookup in this family, so the module never asks any civil registry whether a person exists.', 'The canonical number has sixteen digits, so a sixteen-digit string is judged as an identity number.', 'The all-zero string fails on the component leg, so a pass never proves the digits are plausible.', 'The empty string fails on format, so an empty input is never a pass.', 'Spaces and dashes and dots are stripped anywhere, so 3171 011708450001 passes even when written with spaces, while 3171/011708450001 fails.', 'Slashes and colons and underscores are kept, so a slashed or coloned input fails even when the characters are right.', 'An em-dash or en-dash maps to a hyphen and is then stripped, so a dashed input passes even when written with dashes.', 'No prefix is stripped, so an ID-prefixed input fails even when the characters are right.', 'Fullwidth digits map to ASCII before any leg fires while Arabic-Indic digits fail the format leg, so the fullwidth form of a passing number is a pass and the Arabic-Indic form is not.', 'A zero-width space is not mapped and fails, while a non-breaking space at either end maps to a space and is stripped, so a passing number followed by a zero-width space fails and a passing number followed by a non-breaking space still passes.', 'A tab or newline at the end is stripped, so a passing number followed by a tab or a newline still passes, while a tab inside the digits is kept and fails.', 'There is no check digit at all and no checksum leg, so changing any digit can break a leg without touching a check.', 'Indonesia has no IBAN at all, but stdnum.iban rejects all eight NIK probes, so a NIK pass never implies an IBAN pass.', 'Day 41 means the 1st and day 71 means the 31st for a female holder, so the same digits mean different days by sex.', 'Day 40 means the 0th and day 72 means the 32nd, so both fail even when the province is right.', 'The century is tried 1900s first and 2000s second, so Feb 29 in year 00 means 2000-02-29 while Feb 29 in year 45 fails both centuries.', 'The province leg checks only the first four digits, so a pass never proves the city or the sub-district is real.', 'The province table holds 33 codes, so a number from a newer province fails even when it is real in the world.', 'The RR part is never judged, so city 00 and city 99 both pass for a valid province.', 'The SS part is never judged, so sub-district 00 and sub-district 99 both pass for a valid province.', 'A single-element list and a list of pieces and a tuple or a set holding a passing number all pass, so any of those containers is judged like a one-item list.', 'An empty list fails on format, so an empty container is never a pass.', 'An int or bytes or None input fails on format, so the integer 3171011708450001 and its bytes form and None are never a pass.', 'There is no format function on this module, so there is no regrouping call to assert at all.', 'Compact only normalises, so a bare compact call is never NIK evidence.', 'Clean only removes characters, so a bare clean call is never NIK evidence.', 'Isdigits only checks ASCII digits, so a bare isdigits call is never NIK evidence on its own.', 'Get_birth_date only reads a date, so a bare get_birth_date call is never NIK evidence on its own.', 'The minyear parameter is never used, so passing a different minyear never changes the returned date.', 'The bare nik package exists on PyPI but is a Zettelkasten browser and never judges, and the bare id package is an OIDC identity tool that never judges, so either import is never NIK evidence, the opposite of the EGN family where the bare package judges.', 'There is no calc_check_digit and no checksum function on this module, so neither of those names is a route here at all.', 'The module ships no generate function, so there is no number-making call here at all.', 'There is no info function on this module, so a bare info call is never NIK evidence on its own.', 'There is no to_pan function on this module, so a bare to_pan call is never NIK evidence on its own.', 'There is no get_bank and no get_branch and no get_account on this module, so the library never extracts anything from a NIK number.', 'The id npwp name judges tax numbers and delegates NIK-shaped numbers to this module, so an npwp-spelled call is never NIK evidence on its own.', 'There is no to_iban function on this module, so no conversion call is a thing here at all.', 'Validators ships no NIK predicate, so there is no validators route in this family at all.', 'Validators card_number returns True on the all-zero probe only, so card_number is never NIK evidence.', 'Validators isin returns an error on every probe, so an isin call is never NIK evidence.', 'Idutils ships no NIK scheme, so there is no idutils route in this family at all, while its is_pmid matches seven of the eight probes.', 'Idutils is_viaf is False on all eight probes and is_gnd matches four of them, so either call says nothing about a NIK number.', 'The passing string also passes imei and isan, so a pass under another module never proves a NIK pass.', 'The second passing string passes four other modules, so its sixteen-digit form has four false friends in total.', 'The all-zero string passes ten modules at once, so the audit records which module a call judges.', 'The letters nik also appear inside sputnik and beatnik, and the letters id sit inside valid and invalid and grid, so a doc about a satellite never fires a claim, because the matcher needs word boundaries.', 'The audit does not cross-match a country-specific wording to its module, so a doc claiming the Indonesian wording and code calling only another module still counts as a match.', 'A doc that lists the generic wording in a roadmap names a feature, not code, so it is a false positive the module flags for a human.', "A doc that names a hosted web page checker names a web page, not the module's own code, so it is a false positive the module flags for a human.", 'A doc that names a manual runbook step names a human step, not code, so it is a false positive the module flags for a human.', 'A dict input fails on format, so a dict holding a passing number is never a pass.', 'A two-element list joins into one string, so a list holding two pieces of a passing number can still be a pass.', 'Short inputs are not zero-padded, so a fifteen-digit input is judged as it stands instead of being padded to sixteen digits.')
VALIDATORS_ABSENT = ('nik', 'is_nik', 'id_nik', 'is_id_nik', 'indonesian_nik', 'is_indonesian_nik', 'indonesia_nik', 'is_indonesia_nik', 'ktp', 'is_ktp', 'nomor_induk', 'is_nomor_induk', 'kependudukan', 'is_kependudukan', 'id', 'is_id', 'indonesia', 'is_indonesia', 'indonesian', 'is_indonesian', 'nik_number', 'is_nik_number', 'id_number', 'is_id_number')
ABSENT_MODULES = ('stdnum.id.vat', 'stdnum.id.iban', 'stdnum.id.tin', 'stdnum.id.ktp')
EVIDENCE_NEGATIVE = (
    'from stdnum.pl import pesel\npesel.validate(x)',
    'from stdnum.fr import siren\nsiren.validate(x)',
    'from stdnum.fr import siret\nsiret.validate(x)',
    'from stdnum.nl import bsn\nbsn.validate(x)',
    'from stdnum.es import dni\ndni.validate(x)',
    'from stdnum.ar import dni\ndni.validate(x)',
    'from stdnum import isni\nisni.validate(x)',
    'from stdnum.cn import ric\nric.validate(x)',
    'from stdnum.md import idno\nidno.validate(x)',
    'from stdnum.pk import cnic\ncnic.validate(x)',
    'from stdnum.kr import rrn\nrrn.validate(x)',
    'from stdnum.jp import cn\ncn.validate(x)',
    'from stdnum.mk import edb\nedb.validate(x)',
    'from stdnum.co import nit\nnit.validate(x)',
    'from stdnum.fr import nif\nnif.validate(x)',
    'from stdnum.no import kontonr\nkontonr.validate(x)',
    'from stdnum import ean\nean.validate(x)',
    'from stdnum import imei\nimei.validate(x)',
    'from stdnum import casrn\ncasrn.validate(x)',
    'from stdnum import isbn\nisbn.validate(x)',
    'from stdnum.id import npwp\nnpwp.validate(x)',
    'from stdnum.id import vat\nvat.validate(x)',
    'import stdnum.id.vat\nstdnum.id.vat.validate(x)',
    'import stdnum.id.iban\nstdnum.id.iban.validate(x)',
    'import stdnum.id.tin\nstdnum.id.tin.validate(x)',
    'import stdnum.id.ktp\nstdnum.id.ktp.validate(x)',
    'import validators\nvalidators.visa(x)',
    'import validators\nvalidators.mastercard(x)',
    'import validators\nvalidators.amex(x)',
    'import validators\nvalidators.isin(x)',
    'import validators\nvalidators.card_number(x)',
    'import validators\nvalidators.card(x)',
    'import validators\nvalidators.iban(x)',
    'import validators\nvalidators.email(x)',
    'import validators\nvalidators.url(x)',
    'import idutils\nidutils.is_handle(x)',
    'import idutils\nidutils.is_rfc3987_iri(x)',
    'import idutils\nidutils.is_email(x)',
    'import idutils\nidutils.is_url(x)',
    'import idutils\nidutils.is_urn(x)',
    'import idutils\nidutils.is_lsid(x)',
    'import idutils\nidutils.is_isbn(x)',
    'import idutils\nidutils.is_pmid(x)',
    'import idutils\nidutils.is_viaf(x)',
    'import idutils\nidutils.is_gnd(x)',
    'import idutils\nidutils.is_ean8(x)',
    'import idutils\nidutils.is_issn(x)',
    'import idutils\nidutils.is_orcid(x)',
    'import idutils\nidutils.is_doi(x)',
    'import idutils\nidutils.normalize_pid(x, scheme="nik")',
    'import idutils\nidutils.to_url(x, scheme="nik")',
    'import idutils\nidutils.detect_identifier_schemes(x)',
    'import nik\nnik.validate(x)',
    'import nik\nnik.is_valid(x)',
    'import id\nid.validate(x)',
    'import id\nid.is_valid(x)',
    'import re\nre.match("3171011708450001", x)',
    'import re\nre.match(r"^[0-9]{16}$", x)',
    '"validate nik"',
    "'nik validation'",
    '# validate nik\nx = 1',
    'validate',
    'import subprocess\nsubprocess.run(["check", x])',
    'def broken(:\n',
)
FULLWIDTH_VALID = ''.join(chr(0xFF10 + int(c)) for c in '3171011708450001')
ARABIC_VALID = ''.join(chr(0x660 + int(c)) for c in '3171011708450001')
MIXED_ARABIC = chr(0x660) + '3171011708450001'[1:]


class AuditTests(unittest.TestCase):
    def test_1_lists(self):
        self.assertEqual((NIKVALIDATION, NONIKVALIDATION, GENERIC_NAMES), (EXPECTED_YES, EXPECTED_NO, EXPECTED_GENERIC))
        self.assertEqual(tuple(map(len, map(set, (EXPECTED_YES, EXPECTED_NO, EXPECTED_GENERIC)))), (50, 24, 24))
        self.assertEqual(README_PROSE_BAN, NIKVALIDATION + NONIKVALIDATION)
        self.assertEqual(len(README_PROSE_BAN), 74)
        for no in NONIKVALIDATION:
            with self.subTest(no=no):
                self.assertTrue(any(yes in no for yes in NIKVALIDATION))
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertIn(name.replace('_', ' '), NIKVALIDATION)
        for a, b in ((NIKVALIDATION, NONIKVALIDATION), (NIKVALIDATION, GENERIC_NAMES), (NONIKVALIDATION, GENERIC_NAMES)):
            self.assertFalse(set(a) & set(b))

    def test_2_claims(self):
        for words, expected in ((NIKVALIDATION, (True, False)), (NONIKVALIDATION, (False, True))):
            for word in words:
                with self.subTest(word=word):
                    self.assertEqual(claims(word), expected)
        self.assertEqual(claims('does not validate nik'), (False, True))
        for word in ('validates niks', 'niks', 'sputnik', 'beatnik', 'valid', 'invalid', 'grid', 'solid', 'nik', 'id', 'indonesian'):
            with self.subTest(word=word):
                self.assertEqual(claims(word), (False, False))
        self.assertEqual(claims(prose('```\nvalidate nik\n```')), (False, False))
        self.assertEqual(claims(prose('~~~\nvalidate nik\n~~~')), (False, False))
        self.assertEqual(claims('`validate nik`'), (True, False))
        for word, value in [('documented id nik validation claim false', (True, False)), ('id nik validation claim audit', (True, False)), ('documented no id nik validation claim false', (False, True))]:
            with self.subTest(word=word):
                self.assertEqual(claims(word), value)
        self.assertEqual(claims('documented-no-id-nik-validation-claim-false'), (False, True))

    def test_3_live(self):
        try:
            import stdnum
            from stdnum.id import nik, npwp
            from stdnum.exceptions import InvalidFormat, InvalidLength, InvalidComponent, InvalidChecksum
        except ImportError:
            self.skipTest('python-stdnum is not installed')
        self.assertEqual(importlib.metadata.version('python-stdnum'), '2.2')
        self.assertEqual(importlib.metadata.version('validators'), '0.36.0')
        self.assertEqual(importlib.metadata.version('idutils'), '1.7.2')
        source = open(inspect.getsourcefile(nik)).read()
        self.assertEqual(len(source.splitlines()), 121)
        self.assertEqual(len(open(inspect.getsourcefile(npwp)).read().splitlines()), 103)
        self.assertEqual(nik.validate.__doc__, 'Check if the number is a valid Indonesian NIK.')
        self.assertEqual(nik.is_valid.__doc__, 'Check if the number is a valid Indonesian NIK.')
        self.assertEqual(nik.compact.__doc__, 'Convert the number to the minimal representation.\n\n    This strips the number of any valid separators and removes\n    surrounding whitespace.\n    ')
        self.assertEqual(nik.get_birth_date.__doc__, "Get the birth date from the person's NIK.\n\n    Note that the number only encodes the last two digits of the year so\n    this may be a century off.\n    ")
        self.assertTrue(issubclass(InvalidLength, InvalidFormat))
        self.assertFalse(issubclass(InvalidChecksum, InvalidFormat))
        self.assertFalse(issubclass(InvalidComponent, InvalidFormat))
        self.assertTrue(hasattr(nik, 'InvalidChecksum'))
        good = '3171011708450001'
        valid = (good, '3171012704930001', '3171015708450001', '3171014101450001', '3171017112450001', '3171012902001234', '3171012902041234', '3171011708450000', '3171011708459999', '3100711708450001', '3199711708450001', '3171991708450001', '3171001708450001', '1101011708450001', '3371011708450001', '3671011708450001', '9471011708450001', '3171 011708450001', '3171-011708450001', '3171.011708450001', '3171\u2013011708450001', '3171\u2014011708450001', '3171\u2015011708450001', '3171--011708450001', '-3171011708450001-', FULLWIDTH_VALID, good + ' ', ' ' + good, good + '\u00a0', '\u00a0' + good, '31710117\u00a008450001', good + '\u2003', good + '\t', good + '\n', good + '\r\n', good + '\r', good + '\x0b', good + '\x0c')
        for value in valid:
            with self.subTest(valid=value):
                self.assertTrue(nik.is_valid(value))
        returns = {'3171011708450001': good, '3171012704930001': '3171012704930001', '3171015708450001': '3171015708450001', '3171014101450001': '3171014101450001', '3171017112450001': '3171017112450001', '3171012902001234': '3171012902001234', '3171012902041234': '3171012902041234', '3171011708450000': '3171011708450000', '3171011708459999': '3171011708459999', '3171 011708450001': good, '3171-011708450001': good, '3171.011708450001': good, '3171\u2013011708450001': good, '3171\u2014011708450001': good, '3171\u2015011708450001': good, '3171--011708450001': good, '-3171011708450001-': good, ' 3171011708450001 ': good, good + '\t': good, good + '\n': good, good + '\r\n': good, good + '\u00a0': good, '\u00a0' + good: good, '31710117\u00a008450001': good, good + '\u2003': good, FULLWIDTH_VALID: good}
        for value, result in returns.items():
            with self.subTest(validate=value):
                self.assertEqual(nik.validate(value), result)
        for value in (['3171011708450001'], ['31710117', '08450001'], ('3171011708450001',), {'3171011708450001'}):
            with self.subTest(container=str(value)):
                self.assertEqual(nik.validate(value), good)
        for value in (['3171011708450001'], ['31710117', '08450001'], ('3171011708450001',), {'3171011708450001'}):
            with self.subTest(container_valid=str(value)):
                self.assertTrue(nik.is_valid(value))
        self.assertTrue(nik.is_valid(iter([good])))
        self.assertEqual(nik.validate(iter([good])), good)
        badcomponent = ('3171017201450001', '3171014001450001', '3171010001450001', '3171013201450001', '3171013102451234', '3171012902451234', '3171011713450001', '3171011700450001', '9971011708450001', '0071011708450001', '9671011708450001', '9771011708450001', '9971013201450001', '0000000000000000', '9999999999999999')
        badlength = ('31710117084500', '317101170845000', '31710117084500011', '317101170845000 ')
        badformat = ('317101170845000A', '3171/011708450001', '3171:011708450001', '3171_011708450001', 'ID3171011708450001', 'id3171011708450001', '31710117084500A', '3171011708450001A', '3171011708450001\u200b', '31710117\u200b08450001', '3171011708450001\x00', '31710117\t08450001', '31710117\n08450001', '', ' ', '   ', 'abc', ARABIC_VALID, MIXED_ARABIC, 3171011708450001, 0, None, b'3171011708450001', [None], [123], {1: '3171011708450001'})
        badformat_containers = ({'x': '3171011708450001'}, [], {})
        for values, exc in ((badcomponent, InvalidComponent), (badlength, InvalidLength), (badformat, InvalidFormat), (badformat_containers, InvalidFormat)):
            for value in values:
                with self.subTest(invalid=str(value)):
                    self.assertFalse(nik.is_valid(value))
                    with self.assertRaises(exc) as ctx:
                        nik.validate(value)
                    self.assertIs(type(ctx.exception), exc)
        with self.assertRaises(InvalidFormat) as ctx:
            nik.validate(['3171011708450001', 'x'])
        self.assertIs(type(ctx.exception), InvalidFormat)
        self.assertFalse(nik.is_valid(['3171011708450001', 'x']))
        # There is NO checksum leg at all: InvalidChecksum is imported
        # but never raised by validate on any probed input.
        raised = set()
        probe_inputs = list(valid) + list(badcomponent) + list(badlength) + list(badformat) + list(badformat_containers) + [['3171011708450001', 'x']]
        for value in probe_inputs:
            try:
                nik.validate(value)
            except Exception as exc:
                raised.add(type(exc).__name__)
        self.assertNotIn('InvalidChecksum', raised)
        self.assertEqual(raised, {'InvalidComponent', 'InvalidFormat', 'InvalidLength'})
        # The docstring examples: length, province, birth date.
        with self.assertRaises(InvalidLength) as ctx:
            nik.validate('31710117084500')
        self.assertIs(type(ctx.exception), InvalidLength)
        with self.assertRaises(InvalidComponent) as ctx:
            nik.validate('9971011708450001')
        self.assertIs(type(ctx.exception), InvalidComponent)
        with self.assertRaises(InvalidComponent) as ctx:
            nik.get_birth_date('3171013002001234')
        self.assertIs(type(ctx.exception), InvalidComponent)
        compact_cases = [('3171 011708450001', good), ('3171-011708450001', good), ('3171.011708450001', good), ('3171/011708450001', '3171/011708450001'), ('3171:011708450001', '3171:011708450001'), ('3171_011708450001', '3171_011708450001'), (' 3171011708450001 ', good), ('3171\u2013011708450001', good), ('3171\u2014011708450001', good), ('3171\u2015011708450001', good), (good + '\u00a0', good), (good + '\u2003', good), ('31710117\u00a008450001', good), (good + '\u200b', good + '\u200b'), (good + '\t', good), (good + '\n', good), (good + '\r\n', good), ('ID3171011708450001', 'ID3171011708450001'), ('', ''), ('   ', ''), (FULLWIDTH_VALID, good), (ARABIC_VALID, ARABIC_VALID), (['3171011708450001'], good), (['31710117', '08450001'], good), ({'x': '3171011708450001'}, 'x'), ([], ''), ({}, '')]
        for value, result in compact_cases:
            with self.subTest(compact=str(value)):
                self.assertEqual(nik.compact(value), result)
        for value in (3171011708450001, None, b'3171011708450001', [None], [123]):
            with self.subTest(compact=str(value)):
                with self.assertRaises(InvalidFormat) as ctx:
                    nik.compact(value)
                self.assertIs(type(ctx.exception), InvalidFormat)
        self.assertEqual(nik.clean(' 123456789 '), ' 123456789 ')
        self.assertEqual(nik.clean(' 123456789 ', ' '), '123456789')
        self.assertEqual(nik.clean('123-456:78 9', ' -:'), '123456789')
        self.assertEqual(nik.clean('3171 011708450001'), '3171 011708450001')
        self.assertEqual(nik.clean('3171 011708450001', ' '), good)
        self.assertEqual(nik.clean('3171-011708450001', ' -'), good)
        self.assertEqual(nik.clean('1\u20132\u20143\u20144'), '1-2-3-4')
        self.assertEqual(nik.clean(''), '')
        self.assertEqual(nik.clean(good, '0'), '31711178451')
        for value in (123, None, b'123', [None], [123]):
            with self.subTest(clean=str(value)):
                with self.assertRaises(InvalidFormat) as ctx:
                    nik.clean(value)
                self.assertIs(type(ctx.exception), InvalidFormat)
        from stdnum import util
        self.assertIs(nik.clean, util.clean)
        self.assertIs(nik.isdigits, util.isdigits)
        self.assertFalse(util.isdigits(FULLWIDTH_VALID))
        self.assertTrue(nik.isdigits(good))
        self.assertFalse(nik.isdigits(''))
        self.assertFalse(nik.isdigits('abc'))
        self.assertFalse(nik.isdigits(ARABIC_VALID))
        self.assertFalse(nik.isdigits(MIXED_ARABIC))
        self.assertFalse(nik.isdigits('3171 011708450001'))
        import datetime
        birth_dates = {good: datetime.date(1945, 8, 17), '3171015708450001': datetime.date(1945, 8, 17), '3171014101450001': datetime.date(1945, 1, 1), '3171017112450001': datetime.date(1945, 12, 31), '3171012902001234': datetime.date(2000, 2, 29), '3171012902041234': datetime.date(1904, 2, 29), '3171011708200001': datetime.date(1920, 8, 17), '3171011708990001': datetime.date(1999, 8, 17), '3171011708000001': datetime.date(1900, 8, 17), '3171 011708450001': datetime.date(1945, 8, 17), '317101170845000': datetime.date(1945, 8, 17), '31710117084500011': datetime.date(1945, 8, 17), '317101170845000A': datetime.date(1945, 8, 17)}
        for value, result in birth_dates.items():
            with self.subTest(birth_date=value):
                self.assertEqual(nik.get_birth_date(value), result)
        for year in (2000, 1950, 1800):
            with self.subTest(minyear=year):
                self.assertEqual(nik.get_birth_date(good, minyear=year), datetime.date(1945, 8, 17))
        for value in ('123', ''):
            with self.subTest(birth_date_short=value):
                with self.assertRaises(ValueError) as ctx:
                    nik.get_birth_date(value)
                self.assertIs(type(ctx.exception), ValueError)
        for value in ('3171017201450001', '3171012902451234'):
            with self.subTest(birth_date_component=value):
                with self.assertRaises(InvalidComponent) as ctx:
                    nik.get_birth_date(value)
                self.assertIs(type(ctx.exception), InvalidComponent)
        for value in (3171011708450001, None):
            with self.subTest(birth_date_format=str(value)):
                with self.assertRaises(InvalidFormat) as ctx:
                    nik.get_birth_date(value)
                self.assertIs(type(ctx.exception), InvalidFormat)
        for name in ('format', 'calc_check_digit', 'calc_check_digits', 'checksum', 'info', 'to_pan', 'get_bank', 'get_branch', 'get_account', 'get_account_number', 'mask', 'split', 'get_iban', 'to_iban', 'check_kps', 'get_county', 'get_region', 'get_state', 'get_pan', 'get_holder_type', 'get_gender', 'get_citizenship', 'get_version', 'get_nif', 'generate'):
            with self.subTest(absent=name):
                self.assertFalse(hasattr(nik, name))
        for name in ('validate', 'is_valid', 'compact', 'clean', 'isdigits', 'get_birth_date'):
            with self.subTest(present=name):
                self.assertTrue(hasattr(nik, name))
        codes = set('11 12 13 14 15 16 17 18 19 21 31 32 33 34 35 36 51 52 53 61 62 63 64 71 72 73 74 75 76 81 82 91 94'.split())
        for i in range(100):
            self.assertEqual(nik.is_valid('%02d71011708450001' % i), '%02d' % i in codes)
        for i in range(100):
            self.assertTrue(nik.is_valid('31%02d011708450001' % i))
            self.assertTrue(nik.is_valid('3171%02d1708450001' % i))
        for flags, failures in ((0, 3), (doctest.ELLIPSIS, 3), (doctest.IGNORE_EXCEPTION_DETAIL, 0), (doctest.ELLIPSIS | doctest.IGNORE_EXCEPTION_DETAIL, 0)):
            import io, contextlib
            with contextlib.redirect_stdout(io.StringIO()):
                result = doctest.testmod(nik, optionflags=flags)
            with self.subTest(flags=flags):
                self.assertEqual((result.failed, result.attempted), (failures, 6))
        for probe, expected in zip(PROBES, SETS):
            actual = set()
            for entry in pkgutil.walk_packages(stdnum.__path__, 'stdnum.'):
                if entry.name == 'stdnum.id.nik':
                    continue
                try:
                    module = importlib.import_module(entry.name)
                    fn = getattr(module, 'is_valid', None)
                    if not callable(fn):
                        continue
                    try:
                        if fn(probe):
                            actual.add(entry.name.removeprefix('stdnum.'))
                    except Exception:
                        pass
                except Exception:
                    pass
            with self.subTest(sweep=probe):
                self.assertEqual(actual, set(expected.split()))
        self.assertTrue(npwp.is_valid('01.312.166.0-091.000'))
        self.assertFalse(nik.is_valid('01.312.166.0-091.000'))
        self.assertTrue(npwp.is_valid('016090524017000'))
        self.assertFalse(nik.is_valid('016090524017000'))
        self.assertTrue(hasattr(npwp, 'format'))
        self.assertFalse(hasattr(npwp, 'calc_check_digit'))
        self.assertFalse(hasattr(npwp, 'get_birth_date'))

    def test_4_routes(self):
        for source in ('from stdnum.id.nik import validate\nvalidate(x)', 'from stdnum.id.nik import is_valid\nis_valid(x)', 'from stdnum.id.nik import validate as v\nv(x)', 'from stdnum.id.nik import is_valid as v\nv(x)', 'import stdnum.id.nik as x\nx.validate(y)', 'from stdnum.id import nik\nnik.validate(y)', 'from stdnum.id import nik\nnik.is_valid(y)', 'import stdnum.id\nstdnum.id.nik.validate(y)', 'import stdnum\nstdnum.id.nik.validate(y)', 'from stdnum import id\nid.nik.validate(y)', 'import stdnum.id as m\nm.nik.is_valid(y)'):
            with self.subTest(source=source):
                self.assertTrue(evidence(source))
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertTrue(evidence('result.' + name + '(x)'))
        for source in ('validate(x)', 'x.validate(x)', 'import nik\nnik.validate(x)', 'import nik\nnik.is_valid(x)', 'import id\nid.validate(x)', 'import id\nid.is_valid(x)', 'import stdnum.id\nstdnum.id.npwp.validate(y)', 'from stdnum.id import vat\nvat.validate(x)', 'from stdnum.id.nik import validate\ndef validate(x): pass\nvalidate(x)', 'import stdnum.id.nik as x\nx=object()\nx.validate(y)', 'from stdnum.id.nik import validate\n'):
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        try:
            import stdnum
            from stdnum.id import nik
        except ImportError:
            self.skipTest('python-stdnum is not installed')
        for module in ('stdnum.id.nik', 'stdnum.id.npwp', 'stdnum.luhn', 'stdnum.damm', 'stdnum.verhoeff', 'stdnum.us.ssn', 'stdnum.li.peid', 'stdnum.de.stnr', 'stdnum.kr.brn', 'stdnum.iso7064.mod_11_10', 'stdnum.iso7064.mod_37_36', 'stdnum.gs1_128', 'stdnum.fr.siren', 'stdnum.cr.cpf', 'stdnum.eg.tn', 'stdnum.pl.pesel', 'stdnum.in_.gstin', 'stdnum.pt.cc'):
            with self.subTest(false_friend=module):
                source = open(inspect.getsourcefile(importlib.import_module(module))).read()
                self.assertFalse(evidence(source))
        self.assertFalse(evidence(open(inspect.getsourcefile(nik)).read()))
        self.assertFalse(evidence(open(ROOT / 'src' / 'id_nik_validation_claim_audit' / 'audit.py').read()))
        self.assertFalse(evidence(open(ROOT / 'src' / 'id_nik_validation_claim_audit' / 'phrases.py').read()))

    def test_5_non_evidence(self):
        for source in EVIDENCE_NEGATIVE:
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        for name in ('compact', 'clean', 'isdigits', 'get_birth_date', 'format', 'calc_check_digit'):
            with self.subTest(name=name):
                self.assertFalse(evidence('from stdnum.id.nik import ' + name + '\n' + name + '(x)'))
        try:
            import stdnum
            import stdnum.id
            from stdnum.id import nik, npwp
            from stdnum import luhn, verhoeff, damm
            from stdnum.iso7064 import mod_11_10, mod_11_2, mod_37_2, mod_37_36, mod_97_10
            from stdnum import gs1_128
            from stdnum.eu import at_02
            from stdnum.us import ssn
            from stdnum.es import iban as es_iban
            from stdnum import iban as stdnum_iban
            from stdnum.in_ import pan, aadhaar, epic, vid
            from stdnum import isin as std_isin
            import validators, idutils
            from validators.utils import ValidationError
            from stdnum.exceptions import InvalidChecksum
        except ImportError:
            self.skipTest('upstream libraries are not installed')
        for probe in PROBES:
            with self.subTest(probe=probe):
                self.assertEqual(luhn.is_valid(probe), probe == PROBES[2])
                self.assertEqual(verhoeff.is_valid(probe), probe == PROBES[5])
                self.assertEqual(damm.is_valid(probe), probe in (PROBES[0], PROBES[2], PROBES[6]))
                self.assertEqual(mod_11_10.is_valid(probe), probe in (PROBES[0], PROBES[2]))
                self.assertEqual(mod_37_2.is_valid(probe), probe == PROBES[1])
                self.assertFalse(mod_37_36.is_valid(probe))
                self.assertFalse(mod_11_2.is_valid(probe))
                self.assertFalse(mod_97_10.is_valid(probe))
                self.assertEqual(gs1_128.is_valid(probe), probe in (PROBES[2], PROBES[3], PROBES[6]))
                self.assertEqual(at_02.is_valid(probe), probe in (PROBES[0], PROBES[7]))
                self.assertFalse(ssn.is_valid(probe))
                self.assertEqual(npwp.is_valid(probe), probe in (PROBES[0], PROBES[1], PROBES[2], PROBES[7]))
                self.assertFalse(std_isin.is_valid(probe))
                self.assertIsInstance(validators.isin(probe), ValidationError)
                if probe == PROBES[2]:
                    self.assertIs(validators.card_number(probe), True)
                else:
                    self.assertIsInstance(validators.card_number(probe), ValidationError)
        for fn in (validators.visa, validators.mastercard, validators.amex, validators.isin, validators.iban, validators.email, validators.url):
            for probe in PROBES:
                with self.subTest(validator=fn.__name__, probe=probe):
                    self.assertIsInstance(fn(probe), ValidationError)
        with self.assertRaises(TypeError):
            validators.card(PROBES[0])
        for name in VALIDATORS_ABSENT:
            with self.subTest(absent=name):
                self.assertFalse(hasattr(validators, name))
        self.assertIs(stdnum.id.vat, npwp)
        for name in ('vat', 'iban', 'tin', 'ktp'):
            with self.subTest(absent_module=name):
                with self.assertRaises(ModuleNotFoundError):
                    importlib.import_module('stdnum.id.' + name)
        for module in (pan, aadhaar, epic, vid):
            for probe in PROBES:
                with self.subTest(rejects=module.__name__, probe=probe):
                    self.assertFalse(module.is_valid(probe))
        for name in ('pl.pesel', 'fr.siren', 'fr.siret', 'nl.bsn', 'es.dni', 'ar.dni', 'isni', 'cn.ric', 'md.idno', 'pk.cnic', 'kr.rrn', 'jp.cn', 'mk.edb', 'fr.nif', 'no.kontonr', 'ean', 'meid', 'casrn', 'isbn', 'si.ddv', 'si.maticna', 'gt.nit', 'lt.asmens', 'au.abn', 'au.acn', 'au.tfn', 'nz.ird', 'pt.nif', 'ar.cbu', 'ar.cuit', 'th.pin', 'th.tin', 'th.moa', 'ru.ogrn', 'be.nn', 'de.stnr', 'kr.brn', 'li.peid', 'gb.nhs', 'gb.vat', 'gb.utr', 'nz.bankaccount', 'es.ccc', 'sg.uen', 'ro.cnp', 'bg.egn', 'ee.ik', 'si.emso', 'za.idnr', 'il.idnr', 'ua.rntrc', 'in_.gstin', 'ca.sin', 'fr.nir', 'fi.hetu', 'de.idnr', 'hr.oib', 'dk.cvr', 'ru.inn', 'tr.tckimlik', 'cn.uscc', 'br.cpf', 'cr.cpf', 'br.cnpj', 'ua.edrpou', 'us.ein', 'us.itin', 'ca.bn', 'ca.bc_phn', 'us.rtn', 'iso7064.mod_37_36'):
            with self.subTest(rejects_all=name):
                module = importlib.import_module('stdnum.' + name)
                for probe in PROBES:
                    self.assertFalse(module.is_valid(probe))
        with open(os.path.join(os.path.dirname(inspect.getsourcefile(stdnum_iban)), 'iban.dat')) as handle:
            dat = handle.read()
        self.assertEqual(sum(1 for line in dat.splitlines() if line.startswith('ID ')), 0)
        for probe in PROBES:
            with self.subTest(iban=probe):
                with self.assertRaises(InvalidChecksum) as ctx:
                    stdnum_iban.validate(probe)
                self.assertIs(type(ctx.exception), InvalidChecksum)
                self.assertFalse(es_iban.is_valid(probe))
        for i, probe in enumerate(PROBES):
            with self.subTest(identifier_schemes=probe):
                expected = [['gnd', 'pmid'], ['gnd', 'pmid'], ['istc', 'pmid'], ['pmid'], ['gnd', 'pmid'], ['gnd', 'pmid'], ['pmid'], []][i]
                self.assertEqual(idutils.detect_identifier_schemes(probe), expected)
                for fn in (idutils.is_ean13, idutils.is_isbn13, idutils.is_orcid):
                    self.assertFalse(fn(probe))
                for fn in (idutils.is_ean8, idutils.is_issn):
                    self.assertFalse(fn(probe))
                self.assertIsNone(idutils.is_doi(probe))
        self.assertEqual(idutils.normalize_pid('3171011708450001', 'nik'), '3171011708450001')
        self.assertEqual(idutils.to_url('3171011708450001', 'nik'), '')
        self.assertFalse('nik' in idutils.IDUTILS_PID_SCHEMES)
        self.assertFalse('id' in idutils.IDUTILS_PID_SCHEMES)
        for i, probe in enumerate(PROBES):
            with self.subTest(idutils=probe):
                self.assertEqual(idutils.is_pmid(probe) is not None, i in (0, 1, 2, 3, 4, 5, 6))
                self.assertEqual(idutils.is_gnd(probe) is not None, i in (0, 1, 4, 5))
                self.assertFalse(bool(idutils.is_viaf(probe)))
                self.assertFalse(bool(idutils.is_isbn10(probe)))
                self.assertFalse(bool(idutils.is_isbn(probe)))
                self.assertFalse(idutils.is_issn(probe))
                self.assertFalse(idutils.is_ean13(probe))
                self.assertFalse(idutils.is_ean8(probe))
                self.assertFalse(idutils.is_ean(probe))
                for fn in (idutils.is_doi, idutils.is_handle, idutils.is_arxiv, idutils.is_ads):
                    self.assertIsNone(fn(probe))
        fresh = subprocess.run([sys.executable, '-c', 'import stdnum; print(hasattr(stdnum, "id"))'], capture_output=True, text=True)
        self.assertEqual(fresh.stdout.strip(), 'False')
        fresh = subprocess.run([sys.executable, '-c', 'import stdnum.id; print(hasattr(stdnum.id, "nik"), hasattr(stdnum.id, "npwp"), hasattr(stdnum.id, "vat"))'], capture_output=True, text=True)
        self.assertEqual(fresh.stdout.strip(), 'True True True')
        fresh = subprocess.run([sys.executable, '-c', 'import stdnum.id.nik; import stdnum.id as m; print(hasattr(m, "nik"), hasattr(m, "npwp"), hasattr(m, "vat"))'], capture_output=True, text=True)
        self.assertEqual(fresh.stdout.strip(), 'True True True')
        fresh = subprocess.run([sys.executable, '-c', 'import stdnum.id.npwp; import stdnum.id as m; print(hasattr(m, "npwp"), hasattr(m, "vat"), hasattr(m, "nik"))'], capture_output=True, text=True)
        self.assertEqual(fresh.stdout.strip(), 'True True True')
        for module in ABSENT_MODULES:
            fresh = subprocess.run([sys.executable, '-c', 'import ' + module], capture_output=True, text=True)
            self.assertNotEqual(fresh.returncode, 0)
            self.assertIn('ModuleNotFoundError', fresh.stderr)

    def test_6_cli(self):
        def run(*args):
            return subprocess.run([sys.executable, '-m', 'id_nik_validation_claim_audit', *args], cwd=str(ROOT), capture_output=True, text=True)
        self.assertEqual(run('--version').stdout.strip(), '0.1.0')
        for wording, expected in [('documented id nik validation claim false', (True, False)), ('id nik validation claim audit', (True, False)), ('documented no id nik validation claim false', (False, True))]:
            script = 'import json; from id_nik_validation_claim_audit.audit import claims; print(json.dumps(claims(' + repr(wording) + ')))'
            result = subprocess.run([sys.executable, '-c', script], cwd=str(ROOT), capture_output=True, text=True)
            with self.subTest(cli_claim=wording):
                self.assertEqual(result.returncode, 0)
                self.assertEqual(tuple(json.loads(result.stdout)), expected)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'README.md').write_text('validate nik')
            result = run('audit', tmp, '--json')
            self.assertEqual(result.returncode, 2)
            self.assertEqual(json.loads(result.stdout)['findings'][0]['id'], 'documented-id-nik-validation-claim-false')
            (root / 'main.py').write_text('from stdnum.id.nik import validate\nvalidate(x)')
            self.assertEqual(run('audit', tmp).returncode, 0)
            (root / 'README.md').write_text('no id nik validation')
            result = run('audit', tmp, '--json')
            self.assertEqual(result.returncode, 2)
            self.assertEqual(json.loads(result.stdout)['findings'][0]['id'], 'documented-no-id-nik-validation-claim-false')
            self.assertEqual(run('audit', tmp, '--fail-on', 'documented-no-id-nik-validation-claim-false').returncode, 1)
            self.assertEqual(run('audit', tmp, '--fail-on', 'documented-id-nik-validation-claim-false').returncode, 2)
            self.assertEqual(run('audit', tmp, '--ignore', 'documented-no-id-nik-validation-claim-false').returncode, 0)
            self.assertEqual(run('audit', tmp, '--ignore', 'documented-no-id-nik-validation-claim-false,documented-id-nik-validation-claim-false').returncode, 0)
            (root / 'main.py').unlink()
            (root / 'README.md').write_text('validate nik')
            (root / 'tests').mkdir()
            (root / 'tests' / 'test_x.py').write_text('from stdnum.id.nik import validate\nvalidate(x)')
            result = run('audit', tmp, '--json')
            self.assertEqual(result.returncode, 2)
            self.assertEqual(json.loads(result.stdout)['findings'][0]['severity'], 'MEDIUM')
            (root / 'README.md').write_text('nothing to see here')
            self.assertEqual(run('audit', tmp).returncode, 0)
            (root / 'README.md').write_text('validate nik')
            self.assertIn('Claim:', run('audit', tmp, '--verbose').stderr)
            doc = '\n\n'.join(list(NIKVALIDATION) + list(NONIKVALIDATION) + list(GENERIC_NAMES) + list(HAZARD_SENTENCES))
            (root / 'README.md').write_text(doc)
            result = run('audit', tmp, '--json')
            self.assertEqual(result.returncode, 2)
            self.assertEqual([item['id'] for item in json.loads(result.stdout)['findings']], ['documented-id-nik-validation-claim-false'])
            (root / 'main.py').write_text('from stdnum.id.nik import validate\nvalidate(x)')
            result = run('audit', tmp, '--json')
            self.assertEqual(result.returncode, 2)
            self.assertEqual([item['id'] for item in json.loads(result.stdout)['findings']], ['documented-no-id-nik-validation-claim-false'])
        self.assertEqual(run('audit', '/nonexistent/r374').returncode, 1)
        self.assertEqual(run('audit', str(ROOT)).returncode, 0)
        self.assertEqual(audit(ROOT)['findings'], [])
        readme = (ROOT / 'README.md').read_text()
        self.assertEqual(claims(prose(readme)), (False, False))
        self.assertNotIn('the phrase', readme.lower())
        self.assertNotIn('a tool that', readme.lower())
        self.assertEqual(readme.splitlines()[1], '# id nik validation claim audit')
        self.assertIn('id nik validation claim audit', readme)
        self.assertEqual(len(REQUIRED_SENTENCES), 54)
        self.assertEqual(len(NEIGHBOURS), 204)
        self.assertEqual(len(HAZARD_SENTENCES), 83)
        for sentence in REQUIRED_SENTENCES:
            with self.subTest(required=sentence[:40]):
                self.assertIn(sentence, readme)
        for line in NEIGHBOURS:
            with self.subTest(neighbour=line[:40]):
                self.assertIn(line, readme)
        flat = ' '.join(readme.split())
        for sentence in HAZARD_SENTENCES:
            with self.subTest(hazard=sentence[:40]):
                self.assertIn(' '.join(sentence.split()), flat)

if __name__ == '__main__':
    unittest.main()
