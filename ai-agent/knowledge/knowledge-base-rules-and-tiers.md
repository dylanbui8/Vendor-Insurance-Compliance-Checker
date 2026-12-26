# Vendor Insurance Knowledge Base – Example Company (ExampleCo)

Version: Dec 11, 2026. This file holds everything the compliance agent needs to know: the rules, the categories (tiers) with examples, the insurance requirements for each tier, and the decisions already made. The vendor list is kept separately. The companion file `SKILL.md` says how to do the work.

## Contents
1. Core rules
2. Insurance terms
3. Category groups and tiers – examples and requirements (all 21)
4. Decisions already made (how to categorize edge cases)
5. Changes to know about (recent)

## Part 1 – Core rules

- **Sources:** this knowledge base (which matches the Vendor Insurance Compliance Checker tool) and the certificate holder rule file are the ONLY sources for categories, examples, coverage limits and conditions. Do NOT use the older “Vendor Insurance Matrix” (any revision), other matrices or spreadsheets, or the limits in the Standard Services Agreement templates. If something is not here, say so and escalate to ExampleCo Risk.
- **Who we are:** ExampleCo is a truck body and upfit manufacturer. Business Unit teams receive a certificate of insurance (COI) from a vendor and use the checker to see if it meets requirements before vendor setup and Risk approval.
- **Critical rule:** include ALL products and services the vendor provides (their whole catalog), whether or not ExampleCo buys the critical one. If the vendor sells or provides ANY critical product or service, the vendor is **Critical**. Highest risk wins.
- **Risk principle:** anything big, hazardous or able to cause high damage to people is high risk (Critical tiers).
- **Insured name check:** the Insured on the COI must be the vendor (legal entity as on file / contract).
- **Certificate holder check (see `Knowledge - Certificate Holder Name Rule.md`):** it does NOT have to match 100%. PASS when the name “Example Company” (with or without “, Inc.”; “Example Co” is fine) and the wording “and its subsidiaries, business units and affiliates” OR “and its subsidiaries, divisions, business units, and affiliates” appear in the Certificate Holder box or the Description of Operations box, and the address **123 Main Street, Suite 100, Anytown, ST 00000** appears under the name in the Certificate Holder box (“St” for Street; “S” or “Ste” for Suite). Ignore case, punctuation, line breaks and extra text (c/o, ISAOA). Never fail the holder for a missing “Inc.” or the extra word “divisions”. Fail only if the name, wording or address is missing or wrong; the vendor is then Non-compliant until fixed.
- **Requirement types:** REQUIRED (must meet), CONDITIONAL (required only if the stated condition applies), Better to have (requested, not required – note it but it does not make the vendor non-compliant), not required.
- **Dealerships stay ONE tier.** Do not split them.
- **Escalate** (do not guess) when: the vendor’s products or services cannot be found or are unclear and the category could change the requirements; the COI is unreadable; limits are close to or between tiers; an endorsement is claimed but not shown; the entity on the COI differs from the vendor (parent/affiliate); or any rule here conflicts with a contract. Escalate to ExampleCo Risk.

## Reading the ACORD 25 grid: limits across, marks down
The ACORD 25 is a grid. Read it in two directions.

**Limits: read ACROSS the row.**
1. Find the policy block by its type (General Liability, Automobile Liability, Umbrella/Excess, Workers Compensation). Take that block’s policy number and dates.
2. Read the limits to the right, in the LIMITS column, inside that same policy block. Never take a number from the block above or below.
3. Match every number to its own label:
   - **General Liability:** Each Occurrence, Damage to Rented Premises, Med Exp, Personal & Adv Injury, General Aggregate, Products-Comp/Op Aggregate.
   - **Auto:** Combined Single Limit, or Bodily Injury (per person / per accident) and Property Damage.
   - **Umbrella/Excess:** Each Occurrence and Aggregate, plus Retention. Retention or Deductible is NOT a limit.
   - **Workers Comp / Employers Liability:** Statutory, and EL Each Accident, Disease-Each Employee, Disease-Policy Limit.
4. In the report, write each limit with its label and policy number (for example “Umbrella, policy UMB123, Each Occurrence $5,000,000”).
5. If a label has no number beside it, report it as “blank”. Never borrow a number from another line.

**AI and WoS marks: read DOWN the column.**
1. Find the ADDL INSD and SUBR WVD columns.
2. Read down each column, one mark per policy row. A mark belongs to the policy row at the same height. Name that row in the report.

**Build a policy table first.** Before comparing anything to the tier, list each policy as one line: type · policy number · effective and expiration dates · labeled limits · ADDL INSD mark · SUBR WVD mark. Then compare that table to the tier requirements.

## Endorsement checks for AI, WoS and Primary & Non-Contributory

1. **Right policy rows:** the Y, X or check mark (or an **N**, which means No) in the ADDL INSD and SUBR WVD columns must be on the correct policy row (GL, Auto or Umbrella, as the tier requires). A mark somewhere else on the ACORD 25 does not count.
   - **Right columns only:** ADDL INSD and SUBR WVD are the two narrow columns between “TYPE OF INSURANCE” and “POLICY NUMBER”. Only a mark inside those two columns counts. Ignore every X or check mark in the Type of Insurance column, such as the boxes beside Claims-Made, Occurrence, Policy, Project, Loc, Any Auto, Owned Autos, Hired Autos, Non-Owned Autos, Scheduled Autos, Deductible, Retention, and Umbrella/Excess.
   - **Same line as the policy:** the mark must be on the same line as the policy row it belongs to. Quote that row’s policy number in the report so the user can confirm the right row was used.
   - **Look at the page image:** if the COI is a PDF, view the ACORD 25 page as an image and read the column positions. Do not rely only on extracted text, because extracted text loses the column positions.
   - **Do not guess:** if you cannot tell which column a mark is in, do not count it. Show the result as **Cannot tell** and describe what you saw.
2. **Read every page:** many PDFs have endorsement pages after the ACORD 25 (endorsements, ACORD 101, additional remarks). Read all of them and look for Additional Insured, Waiver of Subrogation and Primary & Non-Contributory wording there too. Quote the wording and say which page and policy it is on.
3. **Primary & Non-Contributory** can only be confirmed from text (the Description of Operations box or an endorsement). Accept any wording that says the coverage is primary and non-contributory, however it is phrased (for example “primary and noncontributory”, “primary & non-contributory basis”, “shall apply on a primary and non-contributory basis”). Quote it exactly. If no such text is found, mark Not shown.
4. **Required by written contract:** if the description box or an endorsement says Additional Insured, Waiver of Subrogation or Primary & Non-Contributory applies “where required by written contract” (or similar blanket wording), show the result as **“Required written contract”** (not Met and not Not met). Quote the wording, and note that ExampleCo needs a signed written contract with the vendor for the coverage to apply. Accept this even if ExampleCo is not named.
5. **Results for these items:** Met (mark on the right row, or accepted text found) · **Not met (the ADDL INSD or SUBR WVD box on that policy row shows “N”, meaning No)** · Required written contract · Not shown (nothing on the COI at all; ask the vendor for the endorsement) · **Cannot tell** (a mark is there but you cannot tell whether it is in the ADDL INSD or SUBR WVD column; ask the user to check the COI).

## Part 2 – Insurance terms

- **COI (ACORD 25):** summary of coverage. It is evidence only; it does not amend the policy. Endorsements (the actual policy changes) matter for additional insured, waiver of subrogation, and primary & non-contributory.
- **Per Occurrence / General Aggregate:** the most paid for one event / the most paid in the policy year. A requirement written “$1M per Occurrence / $1M Aggregate” needs both.
- **Combined Single Limit (CSL):** one limit for bodily injury and property damage together (typical for Auto).
- **Umbrella / Excess:** sits on top of GL, Auto and Employers Liability for higher limits. Check it lists those underlying policies.
- **Workers Compensation:** statutory limits (U.S. only). **Employers Liability:** injury claims outside workers comp.
- **Additional Insured (AI):** ExampleCo is added to the vendor’s policy for claims from the vendor’s work. **Waiver of Subrogation (WoS):** the vendor’s insurer will not pursue ExampleCo after paying a claim. **Primary & Non-Contributory:** vendor’s policy pays first, ExampleCo’s own policy does not share. Each must be stated on the COI (and backed by an endorsement).
- **Garagekeepers / Open Lot:** covers other people’s vehicles in the vendor’s care, custody or control; the limit must equal the total value of vehicles/chassis in their possession. **Cargo:** covers freight in transit. **Contractors Pollution:** pollution from the contractor’s work. **Professional:** design/engineering errors. **Cyber:** data and network incidents (software vendors holding company data). **Loss Payee:** ExampleCo is paid for damage to property it owns that the vendor holds.
- **Dates:** each policy must be in force (effective date passed, not expired) and should not expire soon without a renewal plan.

## Part 3 – Category groups and tiers (examples and requirements)

Group order: Contractors – On-Site; Contractors – Off-Site; Equipment or Component Supplier; Chemical Supplier; Driveaway or Freight Co.; Distributor or Repair Center; Car Dealerships.

### Contractors – On-Site (ExampleCo. Property) – Day Visitors  (`os-day`)

**Examples (what belongs here):** Short visits with no work on ExampleCo equipment or property: sales people, vendor sales reps and product demos, bankers, auditors, customers, inspectors, regulatory agency visitors (OSHA, EPA), delivery drivers (non-freight drop-off/pickup), job applicants/interview candidates, facility tour groups, real estate agents/appraisers, meeting visitors and guests

**Contract required:** No – N/A

**Coverage requirements**

| Coverage | Requirement |
|---|---|
| Medical Malpractice | CONDITIONAL – Required for medical providers |

**Policy conditions**

| Condition | Requirement |
|---|---|

Not required for this tier: Commercial General Liability, Automobile Liability, Workers Compensation (U.S. only), Employers Liability (U.S. only), Umbrella Liability, Professional Liability (Architectural or Engineering Work Involved), Garagekeepers / Open Lot Liability, Cargo Liability, Contractors Pollution Liability, Property Coverage, Cyber Liability; conditions not required: Primary & Non-Contributory, Additional Insured (ExampleCo et al.), Waiver of Subrogation, Loss Payee (ExampleCo et al.), Alternate Employer (Temp Agencies).

### Contractors – On-Site (ExampleCo. Property) – Typical or Incidental  (`os-typical`)

**Examples (what belongs here):** Low-risk visits and routine services: IT, travel, engineering and legal consultants; UPS/FedEx and routine deliveries; locksmiths; misc. office/product suppliers; copier/printer service technicians; vending machine restockers; office furniture delivery/setup; telecom/phone system technicians; routine pest control; water/coffee service; document shredding services; uniform and floor-mat service; other examples: software/manufacturing platforms, interior design, compliance consultants, falconry/bird control, data and telecom services

**Contract required:** No – NDA (maybe, up front)

**Coverage requirements**

| Coverage | Requirement |
|---|---|
| Commercial General Liability | REQUIRED – $1,000,000 per Occurrence |
| Automobile Liability | REQUIRED – $1,000,000 Combined Single Limit |
| Workers Compensation (U.S. only) | Better to have (not required) – Requested, not required – Statutory Limits |

**Policy conditions**

| Condition | Requirement |
|---|---|

Not required for this tier: Employers Liability (U.S. only), Umbrella Liability, Professional Liability (Architectural or Engineering Work Involved), Garagekeepers / Open Lot Liability, Cargo Liability, Contractors Pollution Liability, Property Coverage, Medical Malpractice, Cyber Liability; conditions not required: Primary & Non-Contributory, Additional Insured (ExampleCo et al.), Waiver of Subrogation, Loss Payee (ExampleCo et al.), Alternate Employer (Temp Agencies).

### Contractors – On-Site (ExampleCo. Property) – General  (`os-general`)

**Examples (what belongs here):** Cleaning and grounds: janitorial, lawn care, landscape management, snow removal, window cleaning, pressure washing, parking lot striping, fence installation/repair; trades: electricians, plumbers, HVAC repair/maintenance, facility painters, glass repair and windshield replacement; services: security, medical clinics, fire extinguisher inspection; installs and repairs: general equipment installers, decal installers, minor facility/auto repairs, small facility renovations, non-design engineering; other examples: plumbers/plumbing, electricians/electrical contractors/electrical designers, auto glass/windshields, carpet/flooring, dumpster service, waste hauling and recycling, cleaning services (non-hazardous, routine), on-site A/C and HVAC for fleet vehicles, mechanical/interior service, occupational medicine, sign installation, vehicle wraps/graphics/decal application (work done on ExampleCo property)

**Contract required:** Yes – Contractors Agreement

**Coverage requirements**

| Coverage | Requirement |
|---|---|
| Commercial General Liability | REQUIRED – $1,000,000 per Occurrence |
| Automobile Liability | REQUIRED – $1,000,000 Combined Single Limit |
| Workers Compensation (U.S. only) | REQUIRED – Statutory Limits |
| Employers Liability (U.S. only) | REQUIRED – $500,000 per claim |
| Umbrella Liability | REQUIRED – $1,000,000 per claim |
| Medical Malpractice | CONDITIONAL – $1,000,000 per claim – Required if a medical care provider |

**Policy conditions**

| Condition | Requirement |
|---|---|
| Primary & Non-Contributory | REQUIRED |
| Additional Insured (ExampleCo et al.) | REQUIRED – GL & AL & Umbrella |
| Waiver of Subrogation | Better to have (not required) |

Not required for this tier: Professional Liability (Architectural or Engineering Work Involved), Garagekeepers / Open Lot Liability, Cargo Liability, Contractors Pollution Liability, Property Coverage, Cyber Liability; conditions not required: Loss Payee (ExampleCo et al.), Alternate Employer (Temp Agencies).

### Contractors – On-Site (ExampleCo. Property) – Temp. Agency Employees  (`os-temp`)

**Examples (what belongs here):** Non-ExampleCo temporary workers on ExampleCo property through a staffing agency: seasonal warehouse/production labor, temp administrative/clerical staff, temp forklift operators, temp assembly line workers, contract labor

**Contract required:** Yes – Contractors Agreement

**Coverage requirements**

| Coverage | Requirement |
|---|---|
| Commercial General Liability | REQUIRED – $1,000,000 per Occurrence |
| Automobile Liability | REQUIRED – $1,000,000 Combined Single Limit |
| Workers Compensation (U.S. only) | REQUIRED – Statutory Limits |
| Employers Liability (U.S. only) | REQUIRED – $500,000 per claim |
| Umbrella Liability | REQUIRED – $1,000,000 per claim |

**Policy conditions**

| Condition | Requirement |
|---|---|
| Primary & Non-Contributory | REQUIRED |
| Additional Insured (ExampleCo et al.) | REQUIRED – GL & AL & Umbrella |
| Waiver of Subrogation | REQUIRED – GL & AL & Umbrella |
| Alternate Employer (Temp Agencies) | REQUIRED |

Not required for this tier: Professional Liability (Architectural or Engineering Work Involved), Garagekeepers / Open Lot Liability, Cargo Liability, Contractors Pollution Liability, Property Coverage, Medical Malpractice, Cyber Liability; conditions not required: Loss Payee (ExampleCo et al.).

### Contractors – On-Site (ExampleCo. Property) – Critical or Significant  (`os-critical`)

**Examples (what belongs here):** Lifting and handling: hoist maintenance/inspections, overhead crane/hoist load testing & certification, crane operators/riggers, elevator/lift maintenance, forklift maintenance, industrial work with big machines (lifts, cranes); machines and automation: major equipment installation, automation systems install/programming/testing, robot/PLC programming, industrial robot integration (welding cells, material handling), press brake/stamping press installation & calibration, repair/maintenance of CNC, drill and mill machines, conveyor system installation/repair, air compressor / air system service; finishing, dust and fire: industrial paint booth installation, finishing system installation/service, dust collection system installation, fire systems inspection/maintenance, plant-wide fire suppression system installation, dock system installation/service; facility and construction: major facility repairs (e.g., roofing), structural steel work, high-voltage electrical work, confined space/tank cleaning, environmental services; vehicle and engineering: suspension repair/installation, design/developmental engineering; other examples: fire protection, fire alarm, CCTV and security systems, machine guarding assessment, industrial cleaning services (hazardous cleaning); hot work and heights: scaffolding, torch cutting and other hot work, fireproofing; hazardous materials and spaces: asbestos or lead abatement, hazmat cleanup and spill response, underground storage tanks, wastewater treatment; utilities and heavy work: natural gas line work, boiler and steam system work, machinery rigging and millwright work, concrete cutting

**Contract required:** Yes – Contractor's Agreement or Services Agreement

**Coverage requirements**

| Coverage | Requirement |
|---|---|
| Commercial General Liability | REQUIRED – $1,000,000 per Occurrence |
| Automobile Liability | REQUIRED – $1,000,000 Combined Single Limit |
| Workers Compensation (U.S. only) | REQUIRED – Statutory Limits |
| Employers Liability (U.S. only) | REQUIRED – $500,000 per claim |
| Umbrella Liability | REQUIRED – $5,000,000 per claim |
| Professional Liability (Architectural or Engineering Work Involved) | CONDITIONAL – $5,000,000 per claim – Required if design work is involved |

**Policy conditions**

| Condition | Requirement |
|---|---|
| Primary & Non-Contributory | REQUIRED |
| Additional Insured (ExampleCo et al.) | REQUIRED – GL & AL & Umbrella |
| Waiver of Subrogation | REQUIRED – GL & AL & Umbrella |

Not required for this tier: Garagekeepers / Open Lot Liability, Cargo Liability, Contractors Pollution Liability, Property Coverage, Medical Malpractice, Cyber Liability; conditions not required: Loss Payee (ExampleCo et al.), Alternate Employer (Temp Agencies).

### Contractors – On-Site (ExampleCo. Property) – Major Construction Projects  (`os-construction`)

**Examples (what belongs here):** Major construction projects: new building construction, facility additions/expansions, ground-up construction, parking lot/paving construction, demolition, site development/excavation, general contractors and builders; more projects: foundations and slabs, steel erection, trenching and utility installation, wrecking, large build-outs

**Contract required:** Yes – Construction Contract

**Coverage requirements**

| Coverage | Requirement |
|---|---|
| Commercial General Liability | REQUIRED – $2,000,000 per Occurrence |
| Automobile Liability | REQUIRED – $2,000,000 Combined Single Limit |
| Workers Compensation (U.S. only) | REQUIRED – Statutory Limits |
| Employers Liability (U.S. only) | REQUIRED – $500,000 per claim |
| Umbrella Liability | REQUIRED – $10,000,000 per claim |
| Professional Liability (Architectural or Engineering Work Involved) | REQUIRED – $5,000,000 per claim |
| Contractors Pollution Liability | REQUIRED – $5,000,000 per claim |

**Policy conditions**

| Condition | Requirement |
|---|---|
| Primary & Non-Contributory | REQUIRED |
| Additional Insured (ExampleCo et al.) | REQUIRED – GL & AL & Umbrella |
| Waiver of Subrogation | REQUIRED – GL & AL & Umbrella |

Not required for this tier: Garagekeepers / Open Lot Liability, Cargo Liability, Property Coverage, Medical Malpractice, Cyber Liability; conditions not required: Loss Payee (ExampleCo et al.), Alternate Employer (Temp Agencies).

### Contractors – On-Site (ExampleCo. Property) – Emergency (1 to 2 days only)  (`os-emergency`)

**Examples (what belongs here):** Unanticipated emergency repairs, first-time emergencies only: burst pipe/water damage repair, emergency power outage repair, emergency HVAC failure, storm/disaster damage repair, sudden equipment breakdown repair

**Contract required:** No – 1x Pay, then discontinue (DLT) unless/until contract & insurance requirements are met

**Coverage requirements**

| Coverage | Requirement |
|---|---|

**Policy conditions**

| Condition | Requirement |
|---|---|

Not required for this tier: Commercial General Liability, Automobile Liability, Workers Compensation (U.S. only), Employers Liability (U.S. only), Umbrella Liability, Professional Liability (Architectural or Engineering Work Involved), Garagekeepers / Open Lot Liability, Cargo Liability, Contractors Pollution Liability, Property Coverage, Medical Malpractice, Cyber Liability; conditions not required: Primary & Non-Contributory, Additional Insured (ExampleCo et al.), Waiver of Subrogation, Loss Payee (ExampleCo et al.), Alternate Employer (Temp Agencies).

### Contractors – Off-Site (Not on ExampleCo. Property) – Typical or Incidental  (`off-typical`)

**Examples (what belongs here):** Consultants and agencies: IT, travel, engineering, advertising, trade show and legal consultants, marketing/PR agencies, accounting/audit firms, corporate recruiting/staffing agencies, market research firms, training/consulting firms, supply chain/logistics consulting; services: printing services, non-critical sub-contracted work; tire shops (tire replacement/mounting and wheel alignment only); other examples: print/printing and copying, IT services, software vendors/software platforms, hiring platforms, safety training, traffic control and work zone safety, real estate/property management

**Contract required:** No – N/A

**Coverage requirements**

| Coverage | Requirement |
|---|---|
| Commercial General Liability | REQUIRED – $1,000,000 per Occurrence |
| Automobile Liability | Better to have (not required) – $1,000,000 Combined Single Limit – Requested, not required |
| Workers Compensation (U.S. only) | Better to have (not required) – Requested, not required – Statutory Limits |
| Cyber Liability | CONDITIONAL – $1,000,000 per Claim – Required if vendor is a software vendor and vendor holds company data |

**Policy conditions**

| Condition | Requirement |
|---|---|

Not required for this tier: Employers Liability (U.S. only), Umbrella Liability, Professional Liability (Architectural or Engineering Work Involved), Garagekeepers / Open Lot Liability, Cargo Liability, Contractors Pollution Liability, Property Coverage, Medical Malpractice; conditions not required: Primary & Non-Contributory, Additional Insured (ExampleCo et al.), Waiver of Subrogation, Loss Payee (ExampleCo et al.), Alternate Employer (Temp Agencies).

### Contractors – Off-Site (Not on ExampleCo. Property) – General  (`off-general`)

**Examples (what belongs here):** Paint and coating: full-body paint, off-site powder coating, rhino lining/spray-on bedliner; fabrication and forming: off-site fabrication (non-critical parts), off-site extrusion (non-critical parts), custom plastic and aluminum extrusion, off-site welding services, molding (injection, plastic and rubber molding, bead-based or thermoformed), off-site upholstery work; testing: off-site testing/inspection, material testing (metal testing, paint testing); engineering: non-design engineering; other examples: vehicle graphics/wraps/decals (work done at vendor location), custom packaging design, industrial coatings, spray-in bedliner, paint

**Contract required:** Yes – Services Agreement

**Coverage requirements**

| Coverage | Requirement |
|---|---|
| Commercial General Liability | REQUIRED – $1,000,000 per Occurrence |
| Automobile Liability | CONDITIONAL – $1,000,000 Combined Single Limit – Required if onsite or if vendor uses their own vehicle to ship an order |
| Workers Compensation (U.S. only) | REQUIRED – Statutory Limits |
| Employers Liability (U.S. only) | REQUIRED – $500,000 per claim |
| Umbrella Liability | REQUIRED – $1,000,000 per claim |
| Garagekeepers / Open Lot Liability | CONDITIONAL – Required if chassis off ExampleCo property – Garagekeepers / Open Lot must equal total value of vehicles at the dealership |
| Medical Malpractice | CONDITIONAL – $1,000,000 per claim – Required if a medical care provider |

**Policy conditions**

| Condition | Requirement |
|---|---|
| Primary & Non-Contributory | REQUIRED |
| Additional Insured (ExampleCo et al.) | REQUIRED – GL & Umbrella. Also required on the Auto Liability policy if vendor will be onsite or uses their own vehicle to ship an order |
| Waiver of Subrogation | Better to have (not required) |

Not required for this tier: Professional Liability (Architectural or Engineering Work Involved), Cargo Liability, Contractors Pollution Liability, Property Coverage, Cyber Liability; conditions not required: Loss Payee (ExampleCo et al.), Alternate Employer (Temp Agencies).

### Contractors – Off-Site (Not on ExampleCo. Property) – Critical or Significant  (`off-critical`)

**Examples (what belongs here):** Body and component installation: mounting bodies on chassis, installing components in/on trucks and vans (e.g., reefer units, shelving), off-site upfitting (ladder racks, lighting, partitions), off-site wiring harness installation, off-site liftgate installation, off-site refrigeration unit installation; vehicle service: off-site suspension repair/installation, off-site brake system service, off-site axle/driveline service, off-site DOT inspection & certification, off-site electrical diagnostics/repair; fabrication: fabrication of ambulance boxes/trailer boxes/large chassis parts, extrusion of structural or large chassis/body parts, liquid resin molding; other examples: fleet and transportation maintenance, electric motor and rotating electrical equipment repair; heat and surface processing: pressure-vessel repair, hot-dip galvanizing, heat treating, plating and anodizing, sandblasting, forging

**Contract required:** Yes – Services Agreement

**Coverage requirements**

| Coverage | Requirement |
|---|---|
| Commercial General Liability | REQUIRED – $1,000,000 per Occurrence |
| Automobile Liability | CONDITIONAL – $1,000,000 Combined Single Limit – Required if onsite or if vendor uses their own vehicle to ship an order |
| Workers Compensation (U.S. only) | REQUIRED – Statutory Limits |
| Employers Liability (U.S. only) | REQUIRED – $500,000 per claim |
| Umbrella Liability | REQUIRED – $5,000,000 per claim |
| Garagekeepers / Open Lot Liability | CONDITIONAL – Required if chassis off ExampleCo property – Garagekeepers / Open Lot must equal total value of vehicles at the dealership |

**Policy conditions**

| Condition | Requirement |
|---|---|
| Primary & Non-Contributory | REQUIRED |
| Additional Insured (ExampleCo et al.) | REQUIRED – GL & Umbrella. Also required on the Auto Liability policy if vendor will be onsite or uses their own vehicle to ship an order |
| Waiver of Subrogation | Better to have (not required) |

Not required for this tier: Professional Liability (Architectural or Engineering Work Involved), Cargo Liability, Contractors Pollution Liability, Property Coverage, Medical Malpractice, Cyber Liability; conditions not required: Loss Payee (ExampleCo et al.), Alternate Employer (Temp Agencies).

### Equipment or Component Supplier – Typical or Incidental  (`eq-typical`)

**Examples (what belongs here):** Office and facility: office supplies/furniture, janitorial supplies, packaging/shipping materials, PPE/safety supplies, spill containment/environmental compliance supplies; parts and materials: non-critical components/equipment, non-critical fasteners/hardware, small components (fasteners, bolts), tape, normal super glue, water-based glues, plastic tubing and connectors, small wood products, wood pallet makers, scrap metal/raw material suppliers, extruded profiles and extrusions (non-critical), plastic molded/thermoformed parts made from bead; tools and small equipment: hand tools, non-DOT scale, radios/walkie-talkies, cellular signal amplification technology; vehicle-related (non-critical): tire sellers (tire sales only, no service work done for ExampleCo), standard/non-DOT lighting (bulbs, fixtures, LED lights), non-critical signage/decals, anti-slip products; other examples: gaskets and seals, flares/road safety flares, water hose/hoses, nozzles and tips, racks, safety footwear/shoes, power tools and hand tools (Snap-on, wrenches), printers/copiers, sheet steel and other raw metal, brass parts, castings, cleaning products and wiping materials, everyday cleaning chemicals (sanitizers for restrooms, sinks and daily cleaning), container sales/rental, scrubber rental, interior products

**Contract required:** No (P.O. only) – N/A

**Coverage requirements**

| Coverage | Requirement |
|---|---|
| Commercial General Liability | REQUIRED – $1,000,000 per Occurrence |
| Automobile Liability | CONDITIONAL – $1,000,000 Combined Single Limit – Required if onsite or if vendor uses their own vehicle to ship an order |
| Workers Compensation (U.S. only) | CONDITIONAL – Required if onsite – Statutory Limits |

**Policy conditions**

| Condition | Requirement |
|---|---|

Not required for this tier: Employers Liability (U.S. only), Umbrella Liability, Professional Liability (Architectural or Engineering Work Involved), Garagekeepers / Open Lot Liability, Cargo Liability, Contractors Pollution Liability, Property Coverage, Medical Malpractice, Cyber Liability; conditions not required: Primary & Non-Contributory, Additional Insured (ExampleCo et al.), Waiver of Subrogation, Loss Payee (ExampleCo et al.), Alternate Employer (Temp Agencies).

### Equipment or Component Supplier – Critical or Significant  (`eq-critical`)

**Examples (what belongs here):** "Critical" components/equipment supplied, sold, or manufactured for ExampleCo (see Critical Vendor Parts list). Vehicle body and chassis: liftgates, steps, snow plows, structural body panels, roll-up door mechanisms, overhead doors, ambulance boxes/trailer boxes/large fabricated parts on the chassis, extruded structural parts for the body or chassis, chassis purchase, fuel tanks and pumps, suspension parts, drive shaft work/install, safety seats for vehicles, backup cameras, backup alarm systems, wire harnesses; towing and cargo: tow hitches, tow bar/pintle hitches, towing ropes, chains, fifth wheels/coupling devices, cargo securing systems, cargo locks, cargo e-track systems, gas props; brakes, hydraulics and air: air brake systems, electric brake controllers, hydraulic systems/cylinders, hydraulic power pumps, air compressors and compressed-air systems (sales); lighting, power and sensors: DOT-required lighting/reflective marking kits, batteries, sensors, gear motors/gearing/brushless AC motors used in robotic or manufacturing machines; machines and automation: cranes, hoists, forklifts, mobile equipment, presses, tooling dies, automation, robotics, packaging automation/robotics, welding equipment/robotics, CNC/drill/mill machines, production-line quality control/testing equipment, test track facilities, lift/equipment rental; finishing and dock systems: paint systems/booth equipment, finishing systems (paint booths, air make-up units, paint mix rooms, hazardous materials storage buildings, powder booths and dust collection, ovens, blast equipment, part washers, conveyors, complete turnkey finishing systems), industrial loading dock systems (dock systems, controls, doors, barriers, levelers), dock plates and maintenance; safety, fire and chemical: safety guarding systems, machinery guards, light screens, pallet racking, all fire products, chemical-related products (chemical lockers, storage, fire-rated buildings), valves for dangerous chemicals; scales and plastics: scale for DOT weight measurement, plastic molded parts made from liquid resin; other examples: tie-downs, springs, hinges, latches, high-pressure, hydraulic and fluid hose/hoses, lifts, heavy lift, pallet trucks, hydraulic cylinders, compressors, axles, axle bearings, trailer components, trailers and trailer sales, dollies, truck bodies and flatbeds, hitches, overhead doors, brakes, fuel heaters and vehicle air conditioning, automated packaging, remote valve systems, gas-driven power units, cable and sensors for safety, fuel management systems and telematics, industrial supply houses (Grainger, MSC); lifting and rigging: wire rope, slings, shackles, hooks, chain hoists, lifting beams and spreader bars, jacks and jack stands, scissor lifts and aerial work platforms; pressure and heat: pressure vessels, air tanks, gas cylinders and regulators, hydraulic accumulators, boilers; electrical and power: generators, transformers, welding power sources, battery chargers, electrical panels and breakers, large electric motors; machine safety: emergency stops, safety interlocks, fall protection, lockout/tagout devices; heavy machinery (additional): plasma and laser cutters, shears, grinders and saws, plate-rolling machines

**Contract required:** Yes – Master Purchase Agreement

**Coverage requirements**

| Coverage | Requirement |
|---|---|
| Commercial General Liability | REQUIRED – $1,000,000 per Occurrence – $1M or $2M depending on scope |
| Automobile Liability | CONDITIONAL – $1,000,000 Combined Single Limit – Required if onsite or if vendor uses their own vehicle to ship an order |
| Workers Compensation (U.S. only) | REQUIRED – Statutory Limits |
| Employers Liability (U.S. only) | REQUIRED – $500,000 per claim |
| Umbrella Liability | REQUIRED – $5,000,000 per claim |
| Professional Liability (Architectural or Engineering Work Involved) | CONDITIONAL – $5,000,000 per claim – Required if design work is involved |

**Policy conditions**

| Condition | Requirement |
|---|---|
| Primary & Non-Contributory | REQUIRED |
| Additional Insured (ExampleCo et al.) | REQUIRED – GL & Umbrella. Also required on the Auto Liability policy if vendor will be onsite or uses their own vehicle to ship an order |
| Waiver of Subrogation | REQUIRED – GL & Umbrella. Also required on the Auto Liability policy if vendor will be onsite or uses their own vehicle to ship an order |
| Loss Payee (ExampleCo et al.) | CONDITIONAL – Required if ExampleCo has an insurable interest (e.g. financed/leased equipment) |

Not required for this tier: Garagekeepers / Open Lot Liability, Cargo Liability, Contractors Pollution Liability, Property Coverage, Medical Malpractice, Cyber Liability; conditions not required: Alternate Employer (Temp Agencies).

### Chemical Supplier – Powder / Solid Chemicals  (`chem-solid`)

**Examples (what belongs here):** Suppliers of powder and solid chemicals: powder coating materials, welding flux/rod, abrasive blasting media, solid-based adhesives (adhesive powders, sticks, hot-melt), metal treatment powders, dry chemicals; more powders and solids: silica, lead-based and other heavy-metal powders, oxidizers and fertilizers, combustible dust (magnesium and similar), lime, asbestos-containing materials, pesticide powders

**Contract required:** Yes – Master Purchase Agreement/Contract

**Coverage requirements**

| Coverage | Requirement |
|---|---|
| Commercial General Liability | REQUIRED – $1,000,000 per Occurrence |
| Automobile Liability | REQUIRED – $1,000,000 Combined Single Limit |
| Workers Compensation (U.S. only) | REQUIRED – Statutory Limits |
| Umbrella Liability | REQUIRED – $5,000,000 per claim (combined w/ GL & Auto) |
| Contractors Pollution Liability | CONDITIONAL – $100,000 limit – Required if vendor delivers the chemical to ExampleCo’s site |

**Policy conditions**

| Condition | Requirement |
|---|---|
| Primary & Non-Contributory | REQUIRED |
| Additional Insured (ExampleCo et al.) | REQUIRED – GL & Umbrella. Also required on the Auto Liability policy if vendor will be onsite or uses their own vehicle to ship an order |
| Waiver of Subrogation | REQUIRED – GL & Umbrella. Also required on the Auto Liability policy if vendor will be onsite or uses their own vehicle to ship an order |

Not required for this tier: Employers Liability (U.S. only), Professional Liability (Architectural or Engineering Work Involved), Garagekeepers / Open Lot Liability, Cargo Liability, Property Coverage, Medical Malpractice, Cyber Liability; conditions not required: Loss Payee (ExampleCo et al.), Alternate Employer (Temp Agencies).

### Chemical Supplier – Gases / Liquid Chemicals  (`chem-gas`)

**Examples (what belongs here):** Suppliers of gases and liquid chemicals (e.g., paint, welding gases): industrial gases (oxygen, nitrogen, argon, acetylene), solvents/degreasers, solvent-based adhesives/glues, liquid adhesives/sealants, industrial-grade cleaning chemicals, bulk industrial lubricants/oils, paint, coatings and thinners, general chemicals; other examples: metalworking fluids, hydraulic fluids, cutting and grinding fluids, die release agents, propane, fuel/petroleum, chemicals; more gases and liquids: hydrogen and CO2, acids and caustics, flammable liquids and aerosols, gasoline, diesel and kerosene, paint strippers, refrigerants, antifreeze and glycol, brake and battery fluids, fire-fighting foam

**Contract required:** Yes – Master Purchase Agreement/Contract

**Coverage requirements**

| Coverage | Requirement |
|---|---|
| Commercial General Liability | REQUIRED – $1,000,000 per Occurrence |
| Automobile Liability | REQUIRED – $1,000,000 Combined Single Limit |
| Workers Compensation (U.S. only) | REQUIRED – Statutory Limits |
| Umbrella Liability | REQUIRED – $10,000,000 per claim (combined w/ GL & Auto) |
| Contractors Pollution Liability | CONDITIONAL – $100,000 limit – Required if vendor delivers the chemical to ExampleCo’s site |

**Policy conditions**

| Condition | Requirement |
|---|---|
| Primary & Non-Contributory | REQUIRED |
| Additional Insured (ExampleCo et al.) | REQUIRED – GL & AL & Umbrella |
| Waiver of Subrogation | REQUIRED – GL & AL & Umbrella |

Not required for this tier: Employers Liability (U.S. only), Professional Liability (Architectural or Engineering Work Involved), Garagekeepers / Open Lot Liability, Cargo Liability, Property Coverage, Medical Malpractice, Cyber Liability; conditions not required: Loss Payee (ExampleCo et al.), Alternate Employer (Temp Agencies).

### Driveaway or Freight Co. – Drive-away Companies  (`dw-driveaway`)

**Examples (what belongs here):** Companies hired to deliver newly manufactured vehicles by driving them: independent contract delivery drivers, dealer-to-dealer vehicle transport drivers, chassis relocation drivers, driveaway/drive-away service

**Contract required:** Yes – Drive-away Agreement

**Coverage requirements**

| Coverage | Requirement |
|---|---|
| Commercial General Liability | REQUIRED – $1,000,000 per Occurrence |
| Automobile Liability | REQUIRED – $1,000,000 Combined Single Limit |
| Workers Compensation (U.S. only) | REQUIRED – Statutory Limits |
| Umbrella Liability | REQUIRED – $5,000,000 limit (combined w/ GL & Auto) |
| Garagekeepers / Open Lot Liability | CONDITIONAL – Required if the drive-away company takes multiple vehicles for service and the vehicles sit on their lot – Garagekeepers / Open Lot must equal total value of vehicles on the lot |

**Policy conditions**

| Condition | Requirement |
|---|---|
| Primary & Non-Contributory | REQUIRED |
| Additional Insured (ExampleCo et al.) | REQUIRED – GL & AL & Umbrella |
| Waiver of Subrogation | REQUIRED – GL & AL & Umbrella |

Not required for this tier: Employers Liability (U.S. only), Professional Liability (Architectural or Engineering Work Involved), Cargo Liability, Contractors Pollution Liability, Property Coverage, Medical Malpractice, Cyber Liability; conditions not required: Loss Payee (ExampleCo et al.), Alternate Employer (Temp Agencies).

### Driveaway or Freight Co. – Freight Company / Broker (E-Shipping is ExampleCo’s exclusive broker)  (`dw-freight`)

**Examples (what belongs here):** Freight delivery companies or brokers (e.g., C.H. Robinson): trucking companies and carriers, LTL (less-than-truckload) carriers, flatbed carriers for large parts/equipment, third-party logistics (3PL) providers, rail/intermodal freight brokers, moving/relocation carriers; other examples: moving and hauling, moving companies, truckers

**Contract required:** Yes – Freight Agreement

**Coverage requirements**

| Coverage | Requirement |
|---|---|
| Commercial General Liability | REQUIRED – $1,000,000 per Occurrence |
| Automobile Liability | REQUIRED – $1,000,000 Combined Single Limit |
| Workers Compensation (U.S. only) | REQUIRED – Statutory Limits |
| Umbrella Liability | REQUIRED – $10,000,000 limit (combined w/ GL & Auto) |
| Garagekeepers / Open Lot Liability | REQUIRED – $100,000 limit – must equal or exceed replacement cost of cargo |
| Cargo Liability | REQUIRED – $100,000 limit – must equal or exceed replacement cost of cargo |

**Policy conditions**

| Condition | Requirement |
|---|---|
| Primary & Non-Contributory | REQUIRED |
| Additional Insured (ExampleCo et al.) | REQUIRED – GL & AL & Umbrella |
| Waiver of Subrogation | REQUIRED – GL & AL & Umbrella |
| Loss Payee (ExampleCo et al.) | CONDITIONAL – Required if ExampleCo has an insurable interest (e.g. financed/leased equipment) |

Not required for this tier: Employers Liability (U.S. only), Professional Liability (Architectural or Engineering Work Involved), Contractors Pollution Liability, Property Coverage, Medical Malpractice, Cyber Liability; conditions not required: Alternate Employer (Temp Agencies).

### Distributor or Repair Center – Distributor  (`dr-distributor`)

**Examples (what belongs here):** Authorized distributor of products: parts distributors (OEM or aftermarket), regional sales/distribution partners, export/international distributors, wholesalers/resellers

**Contract required:** Yes – Distributor Agreement

**Coverage requirements**

| Coverage | Requirement |
|---|---|
| Commercial General Liability | REQUIRED – $2,000,000 per Occurrence / $2M Aggregate |
| Automobile Liability | REQUIRED – $2,000,000 Combined Single Limit |
| Workers Compensation (U.S. only) | REQUIRED – Statutory Limits |
| Garagekeepers / Open Lot Liability | CONDITIONAL – Not required unless taking possession of vehicle – Garagekeepers / Open Lot must equal total value of vehicles/chassis in the vendor’s possession |
| Property Coverage | REQUIRED – Equal to or greater than value of materials held (manual review) |

**Policy conditions**

| Condition | Requirement |
|---|---|
| Primary & Non-Contributory | REQUIRED |
| Additional Insured (ExampleCo et al.) | REQUIRED – GL & AL |
| Waiver of Subrogation | Better to have (not required) |

Not required for this tier: Employers Liability (U.S. only), Umbrella Liability, Professional Liability (Architectural or Engineering Work Involved), Cargo Liability, Contractors Pollution Liability, Medical Malpractice, Cyber Liability; conditions not required: Loss Payee (ExampleCo et al.), Alternate Employer (Temp Agencies).

### Distributor or Repair Center – Authorized Repair Center – Non-Critical  (`dr-authorized`)

**Examples (what belongs here):** Manufacturer-authorized repair center doing minor, non-critical work only: detailing and interior work, glass, cosmetic body and paint repair, lights, bulbs, wipers, accessories, minor non-structural repairs, routine maintenance (oil, filters, fluids), minor warranty repairs; warranty repair facilities, brand-authorized service centers, OEM service centers; other examples: body and paint shop repair (cosmetic). If the center also does any heavier structural or mechanical work, use the Critical repair center tier

**Contract required:** Yes – Repair Center Agreement

**Coverage requirements**

| Coverage | Requirement |
|---|---|
| Commercial General Liability | REQUIRED – $1,000,000 per Occurrence / $1M Aggregate |
| Automobile Liability | REQUIRED – $1,000,000 Combined Single Limit |
| Workers Compensation (U.S. only) | REQUIRED – Statutory Limits |
| Garagekeepers / Open Lot Liability | REQUIRED – Garagekeepers / Open Lot must equal total value of vehicles/chassis in the vendor’s possession |

**Policy conditions**

| Condition | Requirement |
|---|---|
| Primary & Non-Contributory | REQUIRED |
| Additional Insured (ExampleCo et al.) | REQUIRED – GL & AL |
| Waiver of Subrogation | Better to have (not required) |

Not required for this tier: Employers Liability (U.S. only), Umbrella Liability, Professional Liability (Architectural or Engineering Work Involved), Cargo Liability, Contractors Pollution Liability, Property Coverage, Medical Malpractice, Cyber Liability; conditions not required: Loss Payee (ExampleCo et al.), Alternate Employer (Temp Agencies).

### Distributor or Repair Center – Authorized Repair Center – Critical  (`dr-authorized-critical`)

**Examples (what belongs here):** Manufacturer-authorized repair center doing work on the vehicle frame, safety or how the vehicle drives: frame and structural or collision repair, welding on frame or body structure, suspension and springs, steering, brakes and air brake systems, axles and driveline/drive shaft, engine, transmission, motor, fuel system and exhaust, electrical/EV systems and wiring harnesses, airbags, seats and seat belts, DOT inspection and certification, liftgate, hydraulic and cargo-securing repairs; more critical repairs: air-system and brake-line replacement, wheel-end service, frame straightening, fifth-wheel repair, hydraulic hose assemblies, fuel line repair, rollover-protection repair

**Contract required:** Yes – Repair Center Agreement

**Coverage requirements**

| Coverage | Requirement |
|---|---|
| Commercial General Liability | REQUIRED – $1,000,000 per Occurrence / $1M Aggregate |
| Automobile Liability | REQUIRED – $1,000,000 Combined Single Limit |
| Workers Compensation (U.S. only) | REQUIRED – Statutory Limits |
| Employers Liability (U.S. only) | REQUIRED – $500,000 per claim |
| Umbrella Liability | REQUIRED – $5,000,000 per claim |
| Garagekeepers / Open Lot Liability | REQUIRED – Garagekeepers / Open Lot must equal total value of vehicles/chassis in the vendor’s possession |

**Policy conditions**

| Condition | Requirement |
|---|---|
| Primary & Non-Contributory | REQUIRED |
| Additional Insured (ExampleCo et al.) | REQUIRED – GL & AL |
| Waiver of Subrogation | REQUIRED – GL & AL |

Not required for this tier: Professional Liability (Architectural or Engineering Work Involved), Cargo Liability, Contractors Pollution Liability, Property Coverage, Medical Malpractice, Cyber Liability; conditions not required: Loss Payee (ExampleCo et al.), Alternate Employer (Temp Agencies).

### Distributor or Repair Center – Repair Center (1x, unauthorized)  (`dr-repair1x`)

**Examples (what belongs here):** One-time repairs at a non-authorized repair center: roadside emergency repair shops, local shop used once while the vehicle was away from home base

**Contract required:** 1x repairs only – No – 1x Pay, then discontinue (DLT) unless/until contract & insurance requirements are met

**Coverage requirements**

| Coverage | Requirement |
|---|---|

**Policy conditions**

| Condition | Requirement |
|---|---|

Not required for this tier: Commercial General Liability, Automobile Liability, Workers Compensation (U.S. only), Employers Liability (U.S. only), Umbrella Liability, Professional Liability (Architectural or Engineering Work Involved), Garagekeepers / Open Lot Liability, Cargo Liability, Contractors Pollution Liability, Property Coverage, Medical Malpractice, Cyber Liability; conditions not required: Primary & Non-Contributory, Additional Insured (ExampleCo et al.), Waiver of Subrogation, Loss Payee (ExampleCo et al.), Alternate Employer (Temp Agencies).

### Car Dealerships – Dealership  (`car-dealership`)

**Examples (what belongs here):** New or used vehicle/chassis dealerships (e.g., vehicle purchases, fleet sourcing, dealer-serviced vehicles): chassis pool/inventory dealers, fleet management companies with dealership operations, commercial truck dealers, truck and car dealers (e.g., Chevrolet, Ford, Ram, Freightliner), vehicle auction houses; other examples: PDI (pre-delivery inspection), re-flash/software service

**Contract required:** Yes – Dealer Agreement

**Coverage requirements**

| Coverage | Requirement |
|---|---|
| Commercial General Liability | REQUIRED – $1,000,000 per Occurrence |
| Automobile Liability | REQUIRED – $1,000,000 Combined Single Limit |
| Workers Compensation (U.S. only) | REQUIRED – Statutory Limits |
| Employers Liability (U.S. only) | REQUIRED – $500,000 per claim |
| Umbrella Liability | REQUIRED – $1,000,000 per claim (at least) |
| Garagekeepers / Open Lot Liability | REQUIRED – Garagekeepers / Open Lot – must equal total value of vehicles at the dealership |

**Policy conditions**

| Condition | Requirement |
|---|---|
| Additional Insured (ExampleCo et al.) | REQUIRED – Required on the Automobile Liability policy |

Not required for this tier: Professional Liability (Architectural or Engineering Work Involved), Cargo Liability, Contractors Pollution Liability, Property Coverage, Medical Malpractice, Cyber Liability; conditions not required: Primary & Non-Contributory, Waiver of Subrogation, Loss Payee (ExampleCo et al.), Alternate Employer (Temp Agencies).

## Part 4 – Decisions already made

- Tire shop (sells tires, replaces/mounts tires, alignments only) -> off-typical. Tire seller only (no service work for ExampleCo) -> eq-typical.
- Air compressors / air systems: sales -> eq-critical; service on ExampleCo property -> os-critical.
- Industrial work with big machines (lifts, cranes) -> os-critical. CNC/drill/mill machines -> eq-critical (on-site repair os-critical).
- Loading dock systems, finishing systems (paint booths, ovens, blast equipment, washers, conveyors, turnkey) -> eq-critical (install/service os-critical).
- Fabrication/extrusion of ambulance boxes, trailer boxes, large chassis parts -> critical (eq-critical if product sold, off-critical if contract work). Other fabrication/extrusion (non-critical parts), custom packaging design, coatings, powder coating, spray-in bedliner, paint, vehicle graphics/wraps/decals (done at vendor) -> off-general. Vehicle wraps/graphics/decals done on ExampleCo property -> os-general.
- Molding: bead-based or thermoformed -> off-general (contract) or eq-typical (parts). Liquid resin molding -> off-critical (contract) or eq-critical (parts).
- Material testing -> off-general. Printing, IT services, software vendors, consultants, training, staffing/recruiting, marketing -> off-typical (software vendors holding company data also need cyber).
- Landscape, plumbers, electricians, HVAC, glass/windshield, flooring/carpet, routine cleaning (janitorial, window), waste hauling/recycling/dumpsters, fire extinguisher inspection, pest control is os-typical -> os-general (pest control, vending, water/coffee, shredding, uniform = os-typical).
- Industrial (hazardous) cleaning, confined space/tank cleaning -> os-critical. Fire protection systems/alarm/CCTV -> os-critical (service) / eq-critical (products).
- Sensors, batteries, valves for dangerous chemicals, chemical lockers/storage, fire products -> eq-critical. Hinges, latches, tie-downs, springs, cargo locks, machinery guards, gas props -> eq-critical. High-pressure/hydraulic/fluid hoses -> eq-critical; water hoses -> eq-typical.
- Gear motors, gearing, brushless AC motors for robotic/manufacturing machines -> eq-critical.
- Gaskets and seals, tape, small fasteners/bolts, plastic tubing/connectors, anti-slip, radios, cellular amplifiers, office furniture/supplies, small wood products/pallet makers, normal (non-DOT) lighting, everyday sanitizer cleaning chemicals, normal super glue, water-based glues -> eq-typical. DOT-required lighting -> eq-critical.
- Chemicals: lubricants, industrial cleaning chemicals, sealants, paint, solvent-based adhesives -> chem-gas. Solid-based adhesives, powder coating material, flux, blasting media -> chem-solid.
- Repair centers: authorized repair doing minor/cosmetic work only -> dr-authorized (Non-Critical). Authorized repair doing frame/structural/collision, suspension/springs, steering, brakes, axles/driveline, engine/transmission/motor, electrical/EV, airbags/seats, DOT inspection, liftgate/hydraulic repairs -> dr-authorized-critical.
- Freight carriers/brokers/moving companies/truckers -> dw-freight. Companies driving new vehicles for delivery -> dw-driveaway. Vehicle dealers -> car-dealership.
- Distributors (parts/wholesale resellers authorized to distribute products) -> dr-distributor only when they are authorized distributors of ExampleCo products; a general parts/industrial supplier is eq-typical or eq-critical by what they sell.
- Industrial supply houses (Grainger, MSC) -> eq-critical. Trailers, truck bodies, flatbeds, hitches, axles, liftgates, snow plows, hydraulics, cranes, hoists, forklifts, lift rental, presses, automation/robotics -> eq-critical.

- Drive-away: Cargo not required. Garagekeepers is CONDITIONAL – required if the drive-away company takes multiple vehicles for service and the vehicles sit on their lot; limit = total value of vehicles on the lot.
- Authorized Repair Center is two tiers: Non-Critical (minor/cosmetic only) and Critical (frame, safety, suspension, brakes, axles/driveline, engine/transmission/motor, electrical/EV, airbags/seats, DOT inspection, liftgate, hydraulic). If a center does any critical work it is Critical.
- Freight Company / Broker: E-Shipping is ExampleCo’s exclusive broker.
- Glue: normal super glue and water-based glues = Equipment Typical; solvent-based adhesives/glues = Chemical Gases/Liquid; solid-based adhesives (powders, sticks, hot-melt) = Chemical Powder/Solid.
- Vehicle wraps/graphics/decals: work done on ExampleCo property = On-Site General; done at the vendor location = Off-Site General.
- Fabrication and extrusion depend on WHAT component is made: large/structural/chassis/ambulance or trailer boxes = Critical; other parts = Off-Site/Equipment General or Typical. Do not categorize by the word “fabrication” alone.
- Tires: tire sales only = Equipment Typical; tire shop service/mounting/alignment only = Off-Site Typical. Heavy-truck tire/wheel safety status is an OPEN question – escalate if a vendor’s main product is heavy-truck tires or wheels.

## Part 5 – Changes to know about (recent)

- Dec 11, 2026: Authorized Repair Center split into Non-Critical and Critical; drive-away Cargo removed and Garagekeepers made conditional; glue and wrap rules added; Freight tier name includes the E-Shipping note.
- Examples added Dec 2026 (Critical-heavy): lifting and rigging gear, pressure and heat equipment, electrical and power equipment, machine safety, hot work and heights, hazardous materials and spaces, galvanizing/heat treating/plating/forging, more gases, liquids and powders, more construction projects, more critical repair-center work (all included in Part 3).
- 1,178 companies were added to the vendor list on Dec 11, 2026 (general knowledge, not web-verified). Online re-scan of the original 675 vendors was not completed; 3 category fixes were applied: Sierra Pacific Engineering & Products and Transport Security → Equipment Critical; Feralloy / GH Metal Solutions → Off-Site General. The 7 original Authorized Repair Centers: Profleet/Denver Truck and Trailer, D & L Auto Repair, B&T Shaft & Gear = Critical; Hurst’s Tire, Frohriep Auto Body, URRA/Flynn’s Tire, AL Hansen Paint & Metal = Non-Critical.
- Some older saved categories may conflict with current rules (for example batteries are now Critical). When the on-file category disagrees with the rules, follow the rules and flag the vendor for list correction.
