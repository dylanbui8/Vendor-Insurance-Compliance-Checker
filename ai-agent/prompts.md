# Prompts

Short prompts you can paste into **any** AI agent (Claude, ChatGPT, Microsoft Copilot, Gemini or your own). The detailed instructions are in the instruction text and knowledge files, so the prompts can stay short. If your agent uses different names for the files, say what they are, for example "the COI review instructions" for `SKILL.md`.

## One COI
```
Check the attached certificate of insurance using the COI review instructions (the SKILL file) and the knowledge files. Use only those files for requirements. Give me the full report.
```

## A folder of COIs (small batches work best)
```
Review the first 3 COIs in the folder "Unchecked COI" using the Batch COI Review Procedure. Give the full Step 3 report for each vendor, then stop and wait.
```
Then send:
```
Next 3.
```

## Summary table for all vendors
```
Give me the Step 4 summary table for every vendor reviewed so far: vendor name, what they do, category, on vendor list, certificate holder, insurance comparison, overall result and items to fix. One row per vendor, all columns filled in.
```
If the assistant shortens the table, ask for it in halves, for example "vendors 1 to 4" and then "vendors 5 to 8".

## If the agent stops early
```
Continue. Do Steps 2 to 4 of the Batch COI Review Procedure for every remaining COI. Do not stop after the checklist and do not shorten any report.
```

## New vendors
```
Give me the newest vendor list: every new vendor from this conversation, with its Vendor ID, category group, tier, website and what they do.
```

## One part only
```
Check only the certificate holder on the attached COI using the certificate holder rule. Quote the wording you found and say which box it was in.
```
```
Show me the policy table for this COI: each policy with its policy number, dates, labeled limits, and the ADDL INSD and SUBR WVD marks. Do not compare to a category yet.
```
