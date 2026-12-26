# AI Agent Kit: let an AI assistant review COIs for you

The web tool helps a person check one vendor at a time. This kit does the same job with an **AI assistant**. Give it a certificate of insurance (or a whole folder of them) and it reads the COI, researches what the vendor does, picks the risk category, compares every coverage and endorsement to the minimums, and writes a report of what to fix.

It is plain text, Word and Excel files, so it is **not tied to one AI product**. It works with any agent that accepts instructions and knowledge documents: **Claude, ChatGPT (custom GPTs), Microsoft Copilot, Google Gemini (Gems)**, or an agent you build yourself with an API or framework. It was written with Claude and tested in a Microsoft Copilot agent that reviewed a folder of real COIs. The other platforms are set up the same way, using the notes below, but have not each been tested.

> **AI can misread documents.** Treat the agent's report as a fast first pass, and have a person confirm anything that matters. See [Limits and responsible use](#limits-and-responsible-use).

## What the agent does

```mermaid
flowchart LR
    A[COI file or folder] --> B[Read the ACORD 25 and endorsement pages]
    B --> C[Check insured and certificate holder]
    C --> D[Research the vendor online and on the vendor list]
    D --> E[Pick one of 21 risk tiers]
    E --> F[Compare each coverage and condition to the minimums]
    F --> G[Report: pass or fail, what to fix, note to the vendor]
```

1. **Reads the whole COI,** including the endorsement pages after the ACORD 25 form.
2. **Checks the insured name and the certificate holder** with a flexible rule (see [`knowledge-certificate-holder-name-rule.md`](knowledge/knowledge-certificate-holder-name-rule.md)). Minor differences such as a missing "Inc." do not fail a COI.
3. **Looks up the vendor** on the built-in vendor list and researches what it sells or does, then picks the category. If any product or service is critical, the vendor is Critical.
4. **Compares the COI to the tier,** one line at a time: limits, policy dates, Additional Insured, Waiver of Subrogation, Primary & Non-Contributory.
5. **Reports the result** with a table, a numbered list of fixes, and a short note ready to send to the vendor.
6. **Handles a folder of COIs** one at a time, then produces one summary table for all vendors, and keeps a log of new vendors with the next Vendor ID.

## What is in this kit

| File | What it is for |
|---|---|
| [`skill/SKILL.md`](skill/SKILL.md) | The agent's main instructions: the 6-step workflow, the report format and the rules. Also as [`SKILL.docx`](skill/SKILL.docx) |
| [`knowledge/knowledge-base-rules-and-tiers.md`](knowledge/knowledge-base-rules-and-tiers.md) | The knowledge base: core rules, how to read the ACORD 25 grid, endorsement checks, the 21 categories with examples and minimum insurance, and decisions already made |
| [`knowledge/knowledge-certificate-holder-name-rule.md`](knowledge/knowledge-certificate-holder-name-rule.md) | How to judge the certificate holder box, with pass and fail examples |
| [`knowledge/knowledge-batch-coi-review-procedure.md`](knowledge/knowledge-batch-coi-review-procedure.md) | The procedure for reviewing a folder of COIs, including "no shortcuts" and small-batch rules |
| [`knowledge/knowledge-vendor-list-id-rules.md`](knowledge/knowledge-vendor-list-id-rules.md) | How Vendor IDs work and how to add a new vendor |
| [`knowledge/vendor-reference-list.xlsx`](knowledge/vendor-reference-list.xlsx) | The vendor list as a spreadsheet (1,863 vendors). Some assistants do not accept CSV, so this is the same data as [`data/vendor-reference-list.csv`](../data/vendor-reference-list.csv) |
| [`knowledge/word/`](knowledge/word) | The knowledge files as Word documents, for assistants that do not read Markdown |
| [`INSTRUCTIONS-SHORT.md`](INSTRUCTIONS-SHORT.md) | A short instruction text (about 5,300 characters) to paste into any agent's instruction box. It fits the 8,000-character limit that Copilot and ChatGPT have, and points the agent to the knowledge files |
| [`knowledge/all-in-one.md`](knowledge/all-in-one.md) | The skill and all four knowledge files joined into one file, for agents that accept only one or a few files. Rebuild it with `python3 tools/build_agent_bundle.py` |
| [`prompts.md`](prompts.md) | Short prompts to paste: one COI, a folder, the summary table, and the new vendor list |

## Example of the report (made-up vendor and numbers)

> **Result: NON-COMPLIANT** (2 items to fix)
> **Vendor:** Sample Hydraulics Supply, Inc. · hydraulic pumps and cylinders, hose assemblies · off-site supplier
> **Category:** Equipment or Component Supplier – Critical or Significant. Reason: supplies hydraulic cylinders used in liftgates (a critical component).
> **Certificate holder:** PASS. Name and wording found in the Certificate Holder box, address matches.
>
> | Coverage | Required | On the COI | Result |
> |---|---|---|---|
> | General Liability, each occurrence | $1,000,000 | GL-4471, $1,000,000 | Met |
> | Workers Compensation | Statutory | WC-2290, Statutory | Met |
> | Employers Liability | $500,000 | WC-2290, $500,000 | Met |
> | Umbrella | $5,000,000 | UMB-8810, Each Occurrence $2,000,000 | **Not met** |
> | Additional Insured (GL and Umbrella) | Required | GL row: Y. Umbrella row: no mark | **Not met** on Umbrella |
> | Primary & Non-Contributory | Required | Description box: "primary and non-contributory" | Met |
>
> **To fix:** 1. Increase Umbrella from $2,000,000 to $5,000,000. 2. Add Additional Insured to the Umbrella policy.

## Set it up (any agent)

Every platform needs the same three things. The table shows where each goes. Then use the notes for your platform.

| What you give the agent | Which file | Where it goes |
|---|---|---|
| **Instructions** (how to behave) | [`INSTRUCTIONS-SHORT.md`](INSTRUCTIONS-SHORT.md) (short) or [`skill/SKILL.md`](skill/SKILL.md) (full) | The agent's instruction / system prompt box |
| **Knowledge** (rules and categories) | The four files in [`knowledge/`](knowledge), and [`skill/SKILL.md`](skill/SKILL.md) | The agent's knowledge / files area |
| **Vendor list** | [`knowledge/vendor-reference-list.xlsx`](knowledge/vendor-reference-list.xlsx) | The same knowledge / files area |

**The simple rule:** put the *short* instructions in the instruction box and everything else in the knowledge files. If a platform has a small instruction limit, never paste the full skill there.

### Which files to upload
| Your agent accepts | Upload |
|---|---|
| Markdown or text files | The files in `knowledge/` and `skill/SKILL.md` |
| Only Word, PDF or Excel files | The files in `knowledge/word/` and `skill/SKILL.docx`, plus the `.xlsx` vendor list |
| Only one or two files | [`knowledge/all-in-one.md`](knowledge/all-in-one.md) (or `knowledge/word/all-in-one.docx`) plus the `.xlsx` vendor list |

### Claude (Projects or skills)
1. Create a **Project** and add the files in `knowledge/` to the project knowledge.
2. Add [`skill/SKILL.md`](skill/SKILL.md) as a skill, or paste [`INSTRUCTIONS-SHORT.md`](INSTRUCTIONS-SHORT.md) into the project instructions. The `name` and `description` lines at the top of `SKILL.md` are how Claude skills are labeled.
3. Start a chat in the project and attach a COI. Use the prompts in [`prompts.md`](prompts.md).

### ChatGPT (custom GPT)
1. Create a GPT (or a ChatGPT Project) and paste [`INSTRUCTIONS-SHORT.md`](INSTRUCTIONS-SHORT.md) into **Instructions**. The instruction box is limited to 8,000 characters.
2. Upload the knowledge files. A GPT can hold up to 10 files, so use the four knowledge files, `SKILL.md` and the `.xlsx` vendor list (6 files), or use `all-in-one.md` plus the `.xlsx` (2 files). ChatGPT works best with spreadsheets as `.xlsx`.
3. Turn on web browsing if you want it to research vendors. Test with one COI, then a few.

### Microsoft Copilot (Copilot Studio or agent builder)
1. Create an agent and paste [`INSTRUCTIONS-SHORT.md`](INSTRUCTIONS-SHORT.md) into the instructions. The limit is 8,000 characters.
2. Add the knowledge files as **Word, PDF or Excel**: the files in `knowledge/word/`, [`skill/SKILL.docx`](skill/SKILL.docx) and the `.xlsx` vendor list. The supported knowledge file types are doc, docx, xls, xlsx, ppt, pptx and pdf, so Markdown and CSV are not accepted.
3. Remove any older insurance matrix or contract templates from the agent's files, because the agent may quote them instead of this knowledge base.
4. Give the agent access to the folder of COIs it should review, or attach the files in the chat. If you attach files in the chat, a file over about 30,000 characters can be cut off unless the code interpreter is on, so give the large knowledge files to the agent as knowledge instead.

### Google Gemini (Gems)
1. Create a Gem and paste [`INSTRUCTIONS-SHORT.md`](INSTRUCTIONS-SHORT.md) (or the full `SKILL.md`) into the instructions.
2. Under **Knowledge**, add the knowledge files. A Gem accepts up to 10 files in formats such as TXT, DOCX, PDF, XLSX and CSV.
3. Google has said that Gems on personal accounts will change into "skills" starting in November 2026. If the screens look different, add the same instructions and files there.

### Any other agent, API or framework
1. Use [`skill/SKILL.md`](skill/SKILL.md) (or the short text) as the **system prompt**. Delete the `name` and `description` front matter if your tool does not use it.
2. Give the agent the knowledge files. Either load them into the context (the files in `knowledge/` total roughly 90,000 characters, so use a long-context model) or put them in a retrieval / file-search store.
3. Use a model that can **read PDFs or images**, because the COI is usually a PDF, and one that can **search the web** if you want it to research vendors. Without web access, ask the user what the vendor does.
4. For a folder of COIs, run one COI at a time (a loop in your code), or follow the batch procedure.

### Tips that apply everywhere
- **Pick the strongest model you have.** The ACORD 25 form is a dense grid, and weaker models misread it more often.
- **Use small batches.** Three COIs at a time gave the best results.
- **Test first.** Run 5 to 10 COIs you already know the answer for, and compare.
- **Limits change.** The numbers above were checked in December 2026 and platforms update them. Check your platform's current limits.

### Make it yours
- Replace "Example Company" / "ExampleCo" and the placeholder holder address (`123 Main Street, Suite 100, Anytown, ST 00000`) with your own.
- Edit the coverage minimums in the knowledge base so they match your risk policy.
- Rebuild the all-in-one file and the Word copies after any edit: `python3 tools/build_agent_bundle.py`.
- Replace the escalation line ("escalate to ExampleCo Risk") with your own contact.
- If you change the short instructions, keep them under your platform's limit. Keep the web tool and the knowledge base in step. The categories and limits are the same in both.

## Lessons learned while building it

These are real problems found while testing with an AI agent (Microsoft Copilot and Claude), and they can happen on any platform, and the fix for each. They are written into the files, and they are worth knowing if you build your own.

| Problem | Fix |
|---|---|
| The agent built a checklist and then **stopped** with "preliminary findings" | A "do not stop after the checklist" rule, and a step-by-step batch procedure |
| After a few vendors the agent **shortened its answers** ("same as above", missing rows) | A "no shortcuts" rule, a progress line ("Vendors completed: X of Y"), and a small-batch prompt (3 COIs at a time) |
| The agent used an **old insurance matrix** it found in its files instead of the current rules | A "sources you may and may not use" rule, and removing the old files |
| It counted an **X in the wrong column** as Additional Insured or Waiver of Subrogation | Read marks **down** the ADDL INSD and SUBR WVD columns, ignore the Type of Insurance column, look at the page as an image, and report "Cannot tell" instead of guessing |
| It attached a **limit to the wrong policy** (for example, an Umbrella limit) | Read limits **across** the policy's own row, match each number to its label, and build a one-line-per-policy table before comparing |
| Strict certificate holder matching **failed good COIs** ("missing Inc.") | A flexible rule that accepts the name and coverage wording in either box, with pass and fail examples |
| The agent could not **remember new vendors** between chats | A "new vendor log" for the current conversation and a rule to give the full log on request. For permanent storage, add vendors to the spreadsheet yourself |

## Limits and responsible use

- **Not a replacement for review.** The agent can misread a page, pick a different category than a person would, or miss an endorsement. Always have someone confirm results that affect a decision.
- **Tested on a small number of COIs.** Check the first several results against the documents before you rely on it.
- **The vendor list is a starting point.** 1,178 of its entries were added from general knowledge and were not verified online. See [`data/README.md`](../data/README.md).
- **Protect the documents.** COIs contain business information. Use an AI service your organization has approved, and follow your company's data rules.
- **Insurance and legal advice.** The kit does not give either. The limits are examples. Set your own with your risk or insurance advisor.
