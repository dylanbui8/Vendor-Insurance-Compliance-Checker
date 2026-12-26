# Reference vendor list

`vendor-reference-list.csv` is the vendor list that is built into both versions of the tool. It has 1,863 vendors, one row per company, with a category (tier) assigned to each.

## Columns

| Column | Description |
|---|---|
| Vendor ID | A prefix and a 10-digit number, for example `EQUI-0000000062`. The prefix comes from the category group (see below) |
| Vendor Name | Company name |
| Website | Company website, blank if not confirmed |
| What they do | Short summary of the vendor's products and services |
| Special Notes | Notes about the entry, for example where it came from and whether it was verified |
| Category Group | One of the 7 category groups |
| Tier | One of the tiers inside the group |
| Date Added | M/D/YYYY |
| Date Last Updated | M/D/YYYY |

### Vendor ID prefixes

| Category Group | Prefix |
|---|---|
| Chemical Supplier | `CHEM` |
| Equipment or Component Supplier | `EQUI` |
| Contractors – On-Site and Contractors – Off-Site (one shared number sequence) | `CTRS` |
| Car Dealerships | `DEAL` |
| Distributor or Repair Center | `DIST` |
| Driveaway or Freight Co. | `DRIV` |

A new vendor gets the next unused number for its prefix. Numbers are never reused.

## How the list is used in the tools

- When you type a vendor name on the **New check** tab, the tool searches the built-in list and your own saved vendors.
- A vendor that matches shows its category and website, and the matching requirements table opens.
- The built-in list is read-only. A vendor is added to **your** vendor list (browser storage or SharePoint) when you save a check for it.
- To import the whole list into your own vendor list, use **Vendor list → Import vendor list (CSV)** and choose this file.

## Accuracy and use

- **Treat the category as a starting point.** A vendor's category depends on everything it sells or does. If a vendor provides any critical product or service, it belongs in a Critical tier, so check the vendor's full catalog before relying on the category.
- **1,178 entries were added from general knowledge** and have not been checked against the vendors' own websites. These rows say so in the *Special Notes* column. Websites may be out of date.
- The other 685 entries are the original vendor list the tool was built with. Categories were assigned with the rules in [`docs/categories-and-requirements.md`](../docs/categories-and-requirements.md).
- The list contains company names for reference only. It is not an endorsement, rating or approval of any company.
- Companies change over time (names, owners, product lines). Review the list against your own vendor records.

## Updating the list

1. Edit `vendor-reference-list.csv`. Keep the column names and use the exact Category Group and Tier names from [`docs/categories-and-requirements.md`](../docs/categories-and-requirements.md).
2. Run `python3 tools/update_builtin_vendors.py` from the repository root. It rebuilds the list that is embedded in both HTML files and stops with an error if it finds a category it does not know.
3. Open both HTML files and try a vendor lookup.
