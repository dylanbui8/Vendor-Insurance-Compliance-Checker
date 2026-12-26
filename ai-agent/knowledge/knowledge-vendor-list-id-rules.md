# Knowledge: Vendor List – ID Rules and How to Add Vendors

**Applies to:** the Vendor COI Compliance Agent (Example Company, "ExampleCo")
**Version:** Dec 15, 2026 (updated)
**Companion file:** `vendor-list-2026-12-15-for-agent.csv` (the current vendor list, 1,864 rows)

## Columns (keep this exact order)
Vendor ID, Vendor Name, Website, What they do, Special Notes, Category Group, Tier, Date Added, Date Last Updated

## Vendor ID rule
Format: **PREFIX-0000000000** (a prefix, a dash, and a 10-digit number with leading zeros). The prefix comes from the vendor's **Category Group**:

| Category Group | Prefix |
|---|---|
| Chemical Supplier | CHEM |
| Equipment or Component Supplier | EQUI |
| Contractors – On-Site (ExampleCo. Property) | CTRS |
| Contractors – Off-Site (Not on ExampleCo. Property) | CTRS |
| Car Dealerships | DEAL |
| Distributor or Repair Center | DIST |
| Driveaway or Freight Co. | DRIV |

- **On-Site and Off-Site contractors share the CTRS prefix and one number sequence.**
- The number is the **next unused number for that prefix**: find the highest number already used for the prefix in the list, add 1, and pad to 10 digits. Numbers are never reused, and gaps in the sequence are normal.
- Highest numbers used as of Dec 15, 2026 (always re-check the file you are given; it may have changed): CHEM-0000000207, EQUI-0000000619, CTRS-0000000848, DEAL-0000000081, DIST-0000000100, DRIV-0000000013. So the next IDs would be CHEM-0000000208, EQUI-0000000620, CTRS-0000000849, DEAL-0000000082, DIST-0000000101, DRIV-0000000014. (Some numbers belong to vendors that were removed as duplicates, for example EQUI-0000000107, 115, 348 and 58; those numbers stay retired and are never reused.)
- When adding several vendors at once, number them in order (the next number, then the one after).
- One legacy row has a DIST ID but an Equipment group. Do not copy that; use the prefix that matches the Category Group.

## Dates
- **Date Added** and **Date Last Updated** use **M/D/YYYY** (for example 12/15/2026), today's date for a new vendor.
- When you change an existing vendor’s category, website or description, update its **Date Last Updated** to today. Do not change Date Added.

## Category Group and Tier (use these exact names)
- Chemical Supplier: Gases / Liquid Chemicals · Powder / Solid Chemicals
- Equipment or Component Supplier: Typical or Incidental · Critical or Significant
- Contractors – On-Site (ExampleCo. Property): Typical or Incidental · General · Critical or Significant · Major Construction Projects
- Contractors – Off-Site (Not on ExampleCo. Property): Typical or Incidental · General · Critical or Significant
- Distributor or Repair Center: Distributor · Authorized Repair Center – Non-Critical · Authorized Repair Center – Critical
- Driveaway or Freight Co.: Drive-away Companies · Freight Company / Broker
- Car Dealerships: Dealership

Pick the tier with the Vendor Insurance Knowledge Base (examples, Critical rule, decisions already made). Use the vendor’s whole catalog: any critical product or service makes the vendor Critical.

## Website, "What they do" and Special Notes
- Website: full address starting with `https://www.` when known; leave blank if you cannot confirm it. Do not guess a web address.
- What they do: a short summary of ALL products and services (for example “hinges, latches, handles and locks for truck bodies”).
- Special Notes: add any useful note (for example “category confirmed from website” or “not web-verified – confirm before use”). Never leave a guess unmarked.

## How to add a new vendor when asked
1. Ask for (or look up) the vendor name, website and what they sell or do.
2. **Check for duplicates first** (the list has just one row per company; if a company does more than one kind of work, use the highest-risk tier for that one row, do not add a second row). Compare the name to the list loosely (ignore Inc, LLC, Co, punctuation and capitals). If a match exists, show it and ask whether to update that row instead of adding a new one.
3. Research what the vendor sells or does, pick the Category Group and Tier, and give a one-line reason.
4. Build the row with the next ID and today’s dates.
5. Show the new row(s) to the user for approval **before** giving the final list. Give the new rows as a table, and the full updated list as a CSV if the user wants it.
6. Do not delete or change existing rows unless the user asks. List every change you made.
7. If you are not sure of the category, say so, show the two possible tiers, and ask the user.
