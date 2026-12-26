# SharePoint version: setup

The SharePoint version stores the vendor list and check history in two SharePoint lists, so everyone with access to the site shares the same data. The tool is one HTML file that you upload to the same SharePoint site.

## Before you start
- You need permission to create lists on a SharePoint site and to upload files to a document library on it.
- The page calls the SharePoint REST API (`/_api/...`) from the browser, using the signed-in user's session. If your organization blocks REST access for this kind of page, the tool will show a connection error. Ask your SharePoint admin, or use the Offline version.
- The people who use the tool need **Contribute** permission on both lists.

## 1. Create the two lists

Create two **blank lists** with these exact names (the names are case-sensitive):

### `VendorList`
| Column (internal name) | Type |
|---|---|
| `Title` (already exists) | Single line of text. Holds the vendor name |
| `VendorID` | Single line of text |
| `Website` | Single line of text |
| `WhatTheyDo` | Multiple lines of text (plain text) |
| `SpecialNotes` | Multiple lines of text (plain text) |
| `CategoryGroup` | Single line of text |
| `Tier` | Single line of text |

The built-in **Created** and **Modified** columns are used as "date added" and "date last updated".

### `CheckHistory`
| Column (internal name) | Type |
|---|---|
| `Title` (already exists) | Single line of text. Holds the vendor name |
| `VendorID` | Single line of text |
| `CategoryGroup` | Single line of text |
| `Tier` | Single line of text |
| `CheckDate` | Date and time |
| `CertHolderMatch` | Yes/No |
| `OverallStatus` | Single line of text |
| `DataJSON` | Multiple lines of text (**plain text**, not rich text, and do not turn on "append changes") |

**Tip:** create each column with a name that has no spaces (for example `WhatTheyDo`). SharePoint fixes the internal name when the column is first created, and renaming it later does not change that internal name.

## 2. Set your site URL

Open `vendor-insurance-tool-sharepoint.html` in a text editor and find this block near the top of the script:

```js
var SP_SITE_URL = 'https://YOURTENANT.sharepoint.com/sites/YOURSITE';
var SP_VENDOR_LIST = 'VendorList';
var SP_HISTORY_LIST = 'CheckHistory';
```

Change `SP_SITE_URL` to your site's address, with no trailing slash. Only change the list names if you named your lists differently.

## 3. Upload and open it from SharePoint

1. Upload the edited HTML file to a **document library on the same site**.
2. Open it from there. The page must be opened from the same site, so a downloaded or local copy of the file will not load the shared data and shows a warning instead.

If your tenant downloads HTML files instead of displaying them, ask your admin about the site's setting for custom scripts and HTML file handling, or embed the file in a page another way your organization allows.

## 4. First run

1. Open the tool. It should say it is connecting to SharePoint, then show the **New check** tab.
2. The tool already includes a **built-in reference list of 1,863 vendors**, so lookups work right away. Your shared `VendorList` starts empty and fills as people save checks. To load your own existing vendor list, go to the **Vendor list** tab and use **Import vendor list (CSV)**. The import expects the columns **Vendor Name**, **Category Group** and **Tier** (required), plus optional **Vendor ID**, **Website**, **What they do** and **Special Notes**.
3. Run a check and save it. It should appear in the **Check history** tab and as an item in the `CheckHistory` list.

## Notes
- Lists hold up to 5,000 items per request in this tool. Very large vendor lists may need paging added to the code.
- Use **Export** in the Vendor list and Check history tabs any time for a local backup copy.
- If two people edit the same vendor at the same time, SharePoint refuses the second save and the tool shows a message that the item was changed by someone else.

## Troubleshooting
| Message | What it usually means |
|---|---|
| Setup needed | `SP_SITE_URL` is still the placeholder. Edit it and upload the file again |
| This page must be opened from within your SharePoint site | You opened a local or downloaded copy. Open the uploaded file from the site |
| Could not load data from SharePoint | A list name or column is misspelled, the user lacks permission, or REST access is blocked |
