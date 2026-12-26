#!/usr/bin/env python3
"""Rebuild the built-in vendor list embedded in both HTML tools from data/vendor-reference-list.csv.

Usage (from the repository root):
    python3 tools/update_builtin_vendors.py

The CSV needs these columns: Vendor Name, Website, Category Group, Tier.
The tool files keep the list in one <script type="application/json" id="vic-vendors"> tag
as [name, tierId, website] triples. Run this after editing the CSV.
"""
import csv, json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / 'data' / 'vendor-reference-list.csv'
TOOLS = [ROOT / 'versions/offline/vendor-insurance-tool-offline.html',
         ROOT / 'versions/sharepoint/vendor-insurance-tool-sharepoint.html']

# (group, tier) -> tier id used inside the tool. Text in parentheses and the broker note are ignored.
TIER_IDS = {
    ('Car Dealerships', 'Dealership'): 'car-dealership',
    ('Chemical Supplier', 'Gases / Liquid Chemicals'): 'chem-gas',
    ('Chemical Supplier', 'Powder / Solid Chemicals'): 'chem-solid',
    ('Contractors – Off-Site', 'Critical or Significant'): 'off-critical',
    ('Contractors – Off-Site', 'General'): 'off-general',
    ('Contractors – Off-Site', 'Typical or Incidental'): 'off-typical',
    ('Contractors – On-Site', 'Day Visitors'): 'os-day',
    ('Contractors – On-Site', 'Typical or Incidental'): 'os-typical',
    ('Contractors – On-Site', 'General'): 'os-general',
    ('Contractors – On-Site', 'Temp. Agency Employees'): 'os-temp',
    ('Contractors – On-Site', 'Critical or Significant'): 'os-critical',
    ('Contractors – On-Site', 'Major Construction Projects'): 'os-construction',
    ('Contractors – On-Site', 'Emergency (1 to 2 days only)'): 'os-emergency',
    ('Distributor or Repair Center', 'Distributor'): 'dr-distributor',
    ('Distributor or Repair Center', 'Authorized Repair Center – Non-Critical'): 'dr-authorized',
    ('Distributor or Repair Center', 'Authorized Repair Center – Critical'): 'dr-authorized-critical',
    ('Distributor or Repair Center', 'Repair Center (1x, unauthorized)'): 'dr-repair1x',
    ('Driveaway or Freight Co.', 'Drive-away Companies'): 'dw-driveaway',
    ('Driveaway or Freight Co.', 'Freight Company / Broker'): 'dw-freight',
    ('Equipment or Component Supplier', 'Critical or Significant'): 'eq-critical',
    ('Equipment or Component Supplier', 'Typical or Incidental'): 'eq-typical',
}

def tier_id(group, tier):
    g = re.sub(r'\s*\(.*\)$', '', group.strip())
    t = re.sub(r'\s*\(.*(broker|Shipping).*\)$', '', tier.strip())
    return TIER_IDS[(g, t)]

def main():
    rows = list(csv.DictReader(open(CSV_PATH, encoding='utf-8-sig')))
    seen, data = set(), []
    for r in rows:
        name = r['Vendor Name'].strip()
        key = re.sub(r'[^a-z0-9]+', ' ', name.lower()).strip()
        if not name or key in seen:
            continue
        seen.add(key)
        try:
            data.append([name, tier_id(r['Category Group'], r['Tier']), r.get('Website', '').strip()])
        except KeyError:
            sys.exit('Unknown Category Group / Tier for vendor: %s (%s / %s)' % (name, r['Category Group'], r['Tier']))
    js = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    pattern = re.compile(r'(<script type="application/json" id="vic-vendors">).*?(</script>)', re.S)
    for path in TOOLS:
        html = path.read_text(encoding='utf-8')
        if not pattern.search(html):
            sys.exit('No vendor data tag found in ' + str(path))
        path.write_text(pattern.sub(lambda m: m.group(1) + js + m.group(2), html, count=1), encoding='utf-8')
        print('Updated %s with %d vendors' % (path.relative_to(ROOT), len(data)))

if __name__ == '__main__':
    main()
