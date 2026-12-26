# Changelog

All notable changes to this project are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/) for its releases: a **major** version changes the data format or breaks saved data, a **minor** version adds features or changes the categories and requirements, and a **patch** version fixes bugs or wording. The date shown in the tool header (for example "Version: Dec 24, 2026") is the release date of the version you are running.

Both tool versions, **Offline** and **SharePoint**, are released together and share the same version number.

## [Unreleased]
Nothing yet.

## [1.5.0] – 2026-12-26

### Added
- **AI Agent Kit now works with any AI agent**, not just Copilot: setup guides for Claude, ChatGPT (custom GPT), Microsoft Copilot, Google Gemini (Gems) and any other agent or API, with a "which files to upload" table.
- `ai-agent/INSTRUCTIONS-SHORT.md`: a short instruction text (about 5,300 characters) that fits the 8,000-character instruction limit and points the agent to the knowledge files.
- `ai-agent/knowledge/all-in-one.md` (and a Word copy): the skill and all four knowledge files in one file, for agents that accept only one or a few files.
- `tools/build_agent_bundle.py`: rebuilds the all-in-one file and the Word copies after you edit the skill or knowledge files.

### Changed
- `ai-agent/skill/SKILL.md` now refers to the knowledge files by their real file names, and no longer depends on one product's wording.
- `ai-agent/prompts.md` is written for any agent.
- README: AI Agent Kit section updated to say it works with any agent.

## [1.4.0] – 2026-12-26

### Added
- **AI Agent Kit** in `ai-agent/`: instructions and knowledge files that let an AI assistant (Claude, Microsoft Copilot or similar) review certificates of insurance with the same rules as the web tool.
  - `skill/SKILL.md`: a 6-step workflow (read the COI, check the insured and certificate holder, research the vendor, pick the category, compare to the requirements, report) and a standard report format.
  - `knowledge/`: the knowledge base (rules, ACORD 25 reading rules, endorsement checks, 21 tiers), the certificate holder rule with pass and fail examples, the batch COI review procedure, the vendor ID rules, and the vendor list as a spreadsheet. Word copies are in `knowledge/word/`.
  - `prompts.md`: ready-to-paste prompts for one COI, a folder of COIs, the summary table and the new vendor log.
  - A table of problems found while testing an agent and how each was fixed, plus an example report and setup steps for Claude and Microsoft Copilot.
- README: a highlighted AI Agent Kit section near the top, and the new files in the repository layout.

### Notes
- No change to the web tool. Both HTML files are unchanged from 1.3.0.
- The company name, address and escalation contact in the agent files are placeholders. Replace them with your own.

## [1.3.0] – 2026-12-24

First public release of the repository.

### Added
- **Built-in reference vendor list** in both versions: 1,863 vendors, each with a category (tier) and website. The list is embedded in the HTML file and is read-only. Your own saved vendors are kept separately.
- **Vendor lookup on the New check tab.** Type at least three characters of a vendor name to see matching vendors with their category. Click one, or type the exact name, and the category and website are filled in. Typing a name that is not in the list shows a message that it may be a new vendor, and you can pick the category by describing what the vendor does.
- `data/vendor-reference-list.csv`: the same list as a spreadsheet with vendor ID, description, notes and dates. It can be imported with the existing **Import vendor list (CSV)** button.
- `tools/update_builtin_vendors.py`: rebuilds the embedded vendor list in both tools from the CSV.
- Documentation: README with the purpose of the tool, a feature overview, how vendor IDs are created, and screenshots, SharePoint setup guide, and a reference of all categories, examples and minimum insurance requirements.
- 18 screenshots of both versions, using demo data.
- MIT license.

### Changed
- Company-specific names and addresses were replaced with the placeholders "Example Company" and "ExampleCo". Categories, examples, limits and conditions are unchanged.
- The Vendor list import hint now says 21 categories (it said 19).
- Release date in the tool header and footer updated to Dec 24, 2026.

### Notes
- 1,178 of the vendors in the reference list were added from general knowledge and were not verified against the vendors' websites. See `data/README.md`.
- No change to the SharePoint list columns or to the Offline browser storage format, so existing data keeps working.

## [1.2.0] – 2026-12-15

### Changed
- **Offline version:** the certificate holder check is now a row in the same four-column layout as the coverage rows (Certificate holder, Minimum required, Meets requirement, Status). Before this change it was a separate checkbox above the table.

## [1.1.0] – 2026-12-11

### Added
- **Authorized Repair Center is now two tiers:** *Non-Critical* (minor and cosmetic work only) and *Critical* (frame, structural and collision, suspension, steering, brakes, axles and driveline, engine and transmission, electrical and EV, airbags and seats, DOT inspection, liftgate and hydraulic work, wheel-end service, frame straightening, fifth-wheel repair). The tool now has 21 tiers.
- Category rule for **glues and adhesives** by type: normal super glue and water-based glues are Equipment Typical, solvent-based adhesives are Chemical Gases / Liquid, and solid-based adhesives (powders, sticks, hot-melt) are Chemical Powder / Solid.
- Category rule for **vehicle wraps, graphics and decals**: work on company property is On-Site General, and work at the vendor's location is Off-Site General.
- Many more examples in the Critical tiers: lifting and rigging gear, pressure and heat equipment, electrical and power equipment, machine safety, hot work and heights, hazardous materials and spaces, galvanizing, heat treating, plating and forging, more gases, liquids and powders, and more construction projects.
- Release date shown at the top and bottom right of the page.

### Changed
- **Drive-away companies:** Cargo coverage is no longer required, and Garagekeepers is now conditional (required only if the company takes multiple vehicles for service and they sit on its lot).
- The **certificate holder** check moved into the Requirements section of the check form.
- The freight tier is now named **Freight Company / Broker**.
- **Offline version:** requirement rows use a *Meets requirement* checkbox with a status badge instead of dropdowns.
- Wording of several examples was tightened. Brake pads and rotors, couplers and kingpins, underride guards, and heavy-truck tire mounting were removed from the Critical examples.

## [1.0.0] – 2026-10

### Added
- Initial release of two versions of the tool:
  - **Offline version:** one HTML file that stores the vendor list and check history in the browser, with JSON and CSV export and import.
  - **SharePoint version:** one HTML file that stores the vendor list and check history in two SharePoint lists, shared by everyone with access to the site.
- Category picker that suggests a tier from a description of what the vendor does, with a browsable list of all categories and examples.
- Requirements table for each tier with the minimum coverage and policy conditions (Additional Insured, Waiver of Subrogation, Primary & Non-Contributory, Loss Payee, Alternate Employer).
- Overall result for each check (Compliant, Compliant – minor gaps, Incomplete – needs review, Non-compliant), a saved vendor list and a check history.

[Unreleased]: ./CHANGELOG.md
[1.5.0]: ./CHANGELOG.md#150--2026-12-26
[1.4.0]: ./CHANGELOG.md#140--2026-12-26
[1.3.0]: ./CHANGELOG.md#130--2026-12-24
[1.2.0]: ./CHANGELOG.md#120--2026-12-15
[1.1.0]: ./CHANGELOG.md#110--2026-12-11
[1.0.0]: ./CHANGELOG.md#100--2026-10
