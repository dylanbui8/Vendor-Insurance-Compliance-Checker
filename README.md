# Vendor Insurance Compliance Checker

A single-file, no-build web tool that helps business teams check a vendor's **certificate of insurance (COI)** before it goes to vendor setup and risk approval.

You describe what the vendor sells or does, the tool suggests the right **risk category (tier)**, shows the **minimum insurance** for that tier, and lets you tick off what the COI actually shows. Anything missing is flagged, so you know what to ask the vendor to fix before it goes any further.

Use it as a **web tool** (one HTML file, offline or on SharePoint), or hand the same rules to an **AI agent** with the included [AI Agent Kit](ai-agent/).

> **Note:** "Example Company" / "ExampleCo" is a placeholder for the company the tool was built for. Replace it with your own company name in the HTML files, and review every insurance limit against your own risk policy. This project is a working tool, not insurance or legal advice.

## 🤖 New: AI Agent Kit (works with any AI agent)

**Let an AI assistant do the first review for you.** The [`ai-agent/`](ai-agent/) folder turns everything in this tool into instructions and knowledge files for **any AI agent: Claude, ChatGPT, Microsoft Copilot, Google Gemini, or your own**, with step-by-step setup for each. Attach a COI, or point the agent at a whole folder of them, and it will:

- 📄 **Read the COI,** including endorsement pages, and check the insured and certificate holder
- 🔎 **Research the vendor** and pick one of the **21 risk tiers**
- ✅ **Compare every coverage and condition** (limits, Additional Insured, Waiver of Subrogation, Primary & Non-Contributory) to the minimums
- 📝 **Write the report:** pass or fail, a numbered list of fixes, and a note you can send to the vendor
- 🗂️ **Review a folder one vendor at a time** and finish with one summary table

The kit includes the agent's instructions, the knowledge base, the certificate holder rule, a batch review procedure, vendor ID rules, the vendor list as a spreadsheet, a short instruction text that fits the 8,000-character limit, an all-in-one file for agents that take one file, ready-to-paste prompts, and a table of **real problems found while testing an agent and how each was fixed** (agents that stop early, shorten answers, read the wrong column of the form, or quote an old document).

**Start here:** [ai-agent/README.md](ai-agent/README.md) · [Setup for each AI](ai-agent/README.md#set-it-up-any-agent) · [Prompts](ai-agent/prompts.md) · [Example report](ai-agent/README.md#example-of-the-report-made-up-vendor-and-numbers)

> AI can misread documents. Use the agent for a fast first pass and have a person confirm decisions. See [Limits and responsible use](ai-agent/README.md#limits-and-responsible-use).

## Purpose

When a company hires a vendor, the vendor sends a certificate of insurance (COI). Someone then has to work out two things: **what kind of risk this vendor brings**, and **whether the insurance on the COI is enough for that risk**. Done from memory or a spreadsheet, this is slow and inconsistent. COIs are often sent back and forth several times because each reviewer asks for something different.

This tool is made for the **business teams that receive the COI**. It gives them one consistent way to:

- **Know right away** which risk category a vendor falls into and what insurance that category needs.
- **Get it right the first time** by listing exactly what is missing or wrong, so the request to the vendor is complete.
- **Cut back-and-forth** between the business team, the vendor, vendor setup and the risk or insurance team.
- **Keep a record** of every vendor, its category and each check, so the same vendor is categorized the same way next time.

The tool does the first check. It does not approve vendors. The risk or insurance team still makes the final decision, especially for unusual cases.

**Guiding principle:** anything big, hazardous, or able to cause high damage to people is high risk. If a vendor sells or provides any critical product or service, the whole vendor is treated as Critical, even if you only buy a small, low-risk item from them.

## Two versions, one tool

Both versions share the same categories, requirements, built-in vendor list and result logic. They differ in **where the data is stored** and in how you record what the COI shows.

| | **Offline version** | **SharePoint version** |
|---|---|---|
| File | [`versions/offline/vendor-insurance-tool-offline.html`](versions/offline/vendor-insurance-tool-offline.html) | [`versions/sharepoint/vendor-insurance-tool-sharepoint.html`](versions/sharepoint/vendor-insurance-tool-sharepoint.html) |
| Where data lives | The browser (localStorage) on one computer | Two SharePoint lists, shared by everyone with access |
| Setup | None. Double-click the file | Create 2 lists, set the site URL, upload the file to the same site |
| Internet needed | No | Yes (your SharePoint site) |
| How you record the COI | Tick a **Meets requirement** box for each requirement | Enter the limits shown on the COI and choose Yes / No for each condition |
| Best for | Trying it out, a single user, or a locked-down machine | A team that needs one shared vendor list and check history |
| Backup | Export / import buttons (JSON and CSV) | Export buttons for a local copy; the data itself is in SharePoint |

**Which one should I use?** Start with the Offline version. If several people need to see the same vendor list and history, move to the SharePoint version (see [docs/sharepoint-setup.md](docs/sharepoint-setup.md)).

## What it does

1. **Intake:** type the vendor name as shown on the COI. The tool searches a **built-in list of 1,863 vendors**. A vendor on the list shows its category and website automatically. A vendor that is not on the list shows a message, so you know it may be new.
2. **Category:** if the vendor is new, describe what it sells or does and the tool suggests a tier, or browse all 21 categories with examples. If the vendor sells or provides any critical product or service, the vendor is **Critical** (highest risk wins).
3. **Requirements and COI comparison:** for the chosen tier, a table lists each coverage (General Liability, Auto, Workers' Comp, Employers Liability, Umbrella, Professional, Garagekeepers, Cargo, Pollution, Property, Cyber and others) and each policy condition (Additional Insured, Waiver of Subrogation, Primary & Non-Contributory, Loss Payee, Alternate Employer). Record what the COI shows. Conditional items have an "applies to this vendor" box.
4. **Certificate holder check** is part of the requirements: the holder on the COI must match the required wording.
5. **Result and records:** the vendor is shown as **Compliant**, **Compliant – minor gaps**, **Incomplete – needs review** or **Non-compliant**. Save the check to the **Vendor list** and **Check history** tabs, with CSV export and import.

## Screenshots

Screenshots use demo data. The SharePoint screenshots were taken against a simulated SharePoint site.

### Offline version

| | |
|---|---|
| **1. A new check** <br/> ![New check](docs/screenshots/offline-01-new-check.png) | **2. Search the built-in vendor list** <br/> ![Vendor lookup](docs/screenshots/offline-02-vendor-lookup.png) |
| **3. Vendor on file: category and website filled in** <br/> ![Vendor on file](docs/screenshots/offline-03-vendor-on-file.png) | **4. Requirements for the category, partly checked** <br/> ![Partial check](docs/screenshots/offline-04-partial-check.png) |
| **5. All requirements met: Compliant** <br/> ![Compliant result](docs/screenshots/offline-05-compliant-result.png) | **6. New vendor: not on the list, category suggested from the description** <br/> ![New vendor](docs/screenshots/offline-06-new-vendor-suggestion.png) |
| **7. Vendor list tab** <br/> ![Vendor list](docs/screenshots/offline-07-vendor-list.png) | **8. Check history tab** <br/> ![Check history](docs/screenshots/offline-08-check-history.png) |

**9. Browse all categories with examples**

![Browse categories](docs/screenshots/offline-09-browse-categories.png)

### SharePoint version

| | |
|---|---|
| **Setup needed message (before the site URL is set)** <br/> ![Setup needed](docs/screenshots/sharepoint-00-setup-needed.png) | **1. A new check, connected to SharePoint** <br/> ![New check](docs/screenshots/sharepoint-01-new-check.png) |
| **2. Search the built-in vendor list** <br/> ![Vendor lookup](docs/screenshots/sharepoint-02-vendor-lookup.png) | **3. Vendor on file: category and website filled in** <br/> ![Vendor on file](docs/screenshots/sharepoint-03-vendor-on-file.png) |
| **4. Enter what the COI shows (partly done)** <br/> ![Partial check](docs/screenshots/sharepoint-04-partial-check.png) | **5. All requirements met: Compliant** <br/> ![Compliant result](docs/screenshots/sharepoint-05-compliant-result.png) |
| **6. New vendor: not on the list** <br/> ![New vendor](docs/screenshots/sharepoint-06-new-vendor-suggestion.png) | **7. Shared vendor list (stored in SharePoint)** <br/> ![Vendor list](docs/screenshots/sharepoint-07-vendor-list.png) |
| **8. Shared check history (stored in SharePoint)** <br/> ![Check history](docs/screenshots/sharepoint-08-check-history.png) | |

## The 21 categories at a glance

| Group | Tiers |
|---|---|
| Contractors – On-Site (company property) | Day Visitors · Typical or Incidental · General · Temp. Agency Employees · Critical or Significant · Major Construction Projects · Emergency (1 to 2 days only) |
| Contractors – Off-Site | Typical or Incidental · General · Critical or Significant |
| Equipment or Component Supplier | Typical or Incidental · Critical or Significant |
| Chemical Supplier | Powder / Solid Chemicals · Gases / Liquid Chemicals |
| Driveaway or Freight Co. | Drive-away Companies · Freight Company / Broker |
| Distributor or Repair Center | Distributor · Authorized Repair Center – Non-Critical · Authorized Repair Center – Critical · Repair Center (1x, unauthorized) |
| Car Dealerships | Dealership |

The full list with examples and the minimum insurance for each tier is in [docs/categories-and-requirements.md](docs/categories-and-requirements.md).

**Guiding risk principle:** anything big, hazardous, or able to cause high damage to people is high risk (a Critical tier).

## Vendor IDs

Every vendor saved in the tool gets a **Vendor ID**. The ID is created automatically when you save a check for a new vendor, and you never have to type it.

**Format:** `PREFIX-0000000000`, which is a four-letter prefix, a dash, and a 10-digit number padded with zeros. Example: `EQUI-0000000062`.

**The prefix comes from the vendor's category group:**

| Category group | Prefix |
|---|---|
| Chemical Supplier | `CHEM` |
| Equipment or Component Supplier | `EQUI` |
| Contractors – On-Site and Contractors – Off-Site | `CTRS` (one shared number sequence) |
| Car Dealerships | `DEAL` |
| Distributor or Repair Center | `DIST` |
| Driveaway or Freight Co. | `DRIV` |

**The number** is the highest number already used for that prefix, plus 1. Each prefix counts on its own, so the first vendor in each group is `...-0000000001`. Gaps in the sequence are normal, for example after a vendor is deleted.

How it behaves:
- **Offline version:** the number is worked out from the vendors saved in that browser.
- **SharePoint version:** the number is worked out from the shared `VendorList`. If two people save a new vendor at the same moment and the number was just taken, the tool detects it and tries the next number (up to 4 attempts).
- **Importing a CSV with a `Vendor ID` column** keeps those IDs, and new vendors continue after the highest imported number. A CSV without IDs gets new IDs.
- **The built-in reference list** has its own IDs in `data/vendor-reference-list.csv`. They are separate from the IDs the tool creates for your saved vendors, unless you import that CSV. See [data/README.md](data/README.md).
- Changing a vendor's name or category later does not change its ID. If the category group changes, the vendor keeps its old ID.

## Quick start (Offline version)

1. Download [`vendor-insurance-tool-offline.html`](versions/offline/vendor-insurance-tool-offline.html).
2. Open it in a modern browser (Chrome, Edge, Firefox, Safari). No server, install or internet connection is needed.
3. Start a check on the **New check** tab.

Your data is saved in that browser on that computer only. Use the export buttons on the **Vendor list** tab to back it up or move it. Clearing the browser's site data deletes it.

## Customizing

- **Company name:** search the HTML files for `Example Company` and `ExampleCo` and replace them.
- **Vendor list:** edit [`data/vendor-reference-list.csv`](data/vendor-reference-list.csv), then run `python3 tools/update_builtin_vendors.py`. See [data/README.md](data/README.md).
- **Categories, examples and limits:** each file has a data-driven `TIERS` block near the top of the script. Edit the examples and the required limits there.
- **Certificate holder wording:** change the `CERT_HOLDER_TEXT` constant.
- Everything is plain HTML, CSS and JavaScript in one file per version. There is no build step and no dependency.

## Repository layout

```
vendor-insurance-compliance-checker/
├── README.md
├── CHANGELOG.md
├── LICENSE
├── versions/
│   ├── offline/vendor-insurance-tool-offline.html
│   └── sharepoint/vendor-insurance-tool-sharepoint.html
├── data/
│   ├── README.md                      (columns, accuracy notes, how to update)
│   └── vendor-reference-list.csv      (the built-in vendor list, 1,863 vendors)
├── tools/
│   └── update_builtin_vendors.py      (rebuilds the embedded list from the CSV)
├── ai-agent/                          (AI Agent Kit)
│   ├── README.md                      (what it does, setup, lessons learned)
│   ├── prompts.md                     (ready-to-paste prompts)
│   ├── skill/SKILL.md                 (the agent's instructions)
│   └── knowledge/                     (knowledge base, rules, vendor list, Word copies)
└── docs/
    ├── sharepoint-setup.md
    ├── categories-and-requirements.md
    └── screenshots/
```

## Limitations

- The tool helps you check a COI. It does not replace review by your risk or insurance team.
- Category suggestions come from keyword matching on your description. Always confirm the category, and escalate when unsure.
- The built-in vendor list is a starting point. 1,178 of its 1,863 entries were compiled from general knowledge and not verified online. Read [data/README.md](data/README.md).
- The Offline version's data is tied to one browser profile.
- The AI Agent Kit is a first-pass helper, not a replacement for a person's review. See [ai-agent/README.md](ai-agent/README.md#limits-and-responsible-use).
- The SharePoint version needs access to the SharePoint REST API, which some organizations restrict. See the setup guide.

## License

MIT. See [LICENSE](LICENSE).

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for the release history.

Created by Dylan Bui.
