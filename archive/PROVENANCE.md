# Provenance

- File: `drsi-2026-12-23.csv.gz` (gzip of the CSV as served; every series in the ONS Retail Sales Index)
- URL: https://www.ons.gov.uk/file?uri=/businessindustryandtrade/retailindustry/datasets/retailsales/current/drsi.csv
- Landing page: https://www.ons.gov.uk/businessindustryandtrade/retailindustry/datasets/retailsales
- Release: 18 December 2026 (next: 22 January 2027). Retrieved 23 December 2026.
- sha256 of the CSV: `bcfe82154c41f4d5eb1ac01b193965431b549fdcb4ddc8528d44cbba33cd9cef`
- sha256 of the .gz: `49a26a4b2a705218add23f5746ec1358cc8f4b4080498dfcf4113e57a69e1845`
- Licence, from https://www.ons.gov.uk/help/termsandconditions : "Most content on this website is subject to Crown copyright protection and is published under the Open Government Licence (OGL)". The listed exemptions are photographs, illustrations and videos.
- robots.txt: none (https://www.ons.gov.uk/robots.txt returned 404 on 23 December 2026). The terms set no limit on scripted access.
- Rebuild from this copy: `gunzip -k` it, then `python3 scripts/build.py <file>`.

Used for checking, not archived: the main reference tables (mainreferencetables.xlsx, sheets KPSA and CPSA; source of the £515 billion for 2024 in Table 1 M) and pounds data (poundsdata.xlsx), same release. Geographic coverage is from the ONS quality and methodology report: "it does not include Northern Ireland, the Isle of Man or the Channel Islands".
