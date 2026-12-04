# Specialty Systems and Trades

For each specialty: who must be licensed or certified, which standard governs (check the adopted edition), what to look for in submittals, common scope gaps, required tests, and what can stall the job. Licensing classifications and code editions change; verify them in current official sources.

Last reviewed: 2026-12-04

## Trade licensing by state (verify current classes)

- **California (CSLB):** specialty contractors need the matching license class. Common ones on commercial TIs: C-10 Electrical, C-16 Fire Protection, C-20 Warm-Air Heating, Ventilating and Air-Conditioning, C-36 Plumbing, C-7 Low Voltage Systems, C-11 Elevator. Check the class on the CSLB license lookup, not the sub's letterhead. Public works also need DIR registration.
- **Washington (L&I):** contractors register with L&I. Electrical work needs an electrical contractor license and certified electricians, and L&I (or a city with its own program, such as Seattle) issues electrical permits and inspections. Plumbing work needs certified plumbers. Elevator work runs through L&I's elevator program. Check status on L&I's Verify a Contractor tool.
- **Other states:** look up the state licensing board and any city-level licensing (some large cities license trades separately).

## Fire sprinkler (NFPA 13, or 13R/13D where applicable)

- Usually a deferred submittal: shop drawings and hydraulic calculations reviewed by the building or fire official before install. Get the current water flow test, not an old one.
- Gaps: head relocation for new ceilings vs full redesign, seismic bracing, FDC and backflow work, drains and test outlets, fire watch during impairment, ceiling coordination.
- Tests: hydrostatic test, main drain, inspector's test, fire official acceptance. Shutdowns of a live system need building owner and fire department notice.

## Fire alarm (NFPA 72)

- Deferred submittal with device layouts, battery and voltage drop calcs. Must tie into the existing panel and monitoring; get the building's fire alarm vendor and any proprietary panel restrictions before bid.
- Gaps: duct detectors and HVAC shutdown interface, door hold-open and access control release, elevator recall, notification coverage for new rooms, monitoring company programming, after-hours testing.
- Tests: pre-test, fire official acceptance test, record of completion. In healthcare and high-rises, budget after-hours testing and fire watch.

## Elevators and lifts (ASME A17.1 and state elevator rules)

- State or city elevator permits and inspection; long equipment lead times. Cab finishes in a TI often need elevator contractor involvement and weight limits.
- Gaps: pit and machine room work by others (sump, lighting, receptacles, fire-rated walls), phone line or cellular communicator, fire alarm recall interface, temporary use during construction.

## Commercial kitchens (NFPA 96, mechanical code, health department)

- Health department plan review and pre-opening inspection, separate from the building permit. Type I hood, grease duct (enclosure, cleanouts, clearances), fire suppression system (UL 300), make-up air.
- Gaps: grease interceptor sizing and location, gas piping and shutoffs, walk-in cooler electrical and condensate, floor sinks, wall protection, hood fire suppression tie-in to fire alarm and gas shutoff.

## Laboratories and fume hoods

- Fume hood certification (ASHRAE 110 test where specified), lab exhaust, makeup air and pressure relationships, emergency eyewash and showers (ANSI Z358.1), chemical storage and control areas (fire code), lab gases.
- Gaps: exhaust fan and stack on the roof, controls and alarms, casework vs MEP coordination, testing and balancing to the lab's pressure scheme.

## Pharmacy compounding and cleanrooms (USP 797 and USP 800)

- Classified rooms (ISO class per the design), pressure cascades, HEPA filtration, room finishes that are cleanable and sealed, and hazardous-drug negative pressure rooms with external exhaust. State board of pharmacy licensing and inspection may apply.
- Tests: room certification by a qualified certifier (airflow, pressure, particle counts, HEPA leak) before use. Budget recertification after any change.
- Gaps: pass-throughs, sealed penetrations, ceiling system type, controls and alarms, temporary cleanliness protocol during construction.

## Imaging (X-ray, CT, MRI, nuclear medicine)

- Radiation shielding designed by a qualified medical physicist; state radiation control program review may be required (in Washington, DOH radiation protection; in California, CDPH radiologic health). Lead-lined walls, doors, and frames installed and inspected before cover.
- MRI: RF shielding by a specialty vendor, magnetic field zones, quench pipe, structural support and rigging path for delivery.
- Gaps: equipment vendor requirements (power quality, cooling, floor flatness), who furnishes and installs equipment supports, schedule of vendor installs.

## Data centers and critical IT rooms

- Redundant power and cooling, UPS and generator, clean agent or preaction fire suppression, raised floor or overhead distribution, commissioning in levels.
- Gaps: owner-furnished equipment coordination, cable management and grounding, leak detection, integrated systems testing with the owner's IT team.

## Seismic bracing and anchorage

- Nonstructural components (MEP, ceilings, equipment, storage racks) need bracing and anchorage per ASCE 7 as adopted. In high seismic areas (California and western Washington), special inspection and, for essential facilities, certification of equipment may apply.
- Gaps: who designs bracing (delegated design by each trade vs engineer of record), ceiling bracing and perimeter clips, flexible connections at seismic joints.

## Accessibility

- California: CBC Chapter 11B for public accommodations and commercial facilities; path of travel upgrades are often triggered by alterations (check the current valuation threshold and exceptions). A Certified Access Specialist (CASp) inspection may be requested by the owner.
- Washington and others: IBC Chapter 11 with ICC A117.1 as adopted, plus the federal ADA Standards. Accessible route, restrooms, door hardware, and signage are common punch items.

## Energy code and commissioning

- California: Title 24 Part 6 compliance forms (certificates of installation and acceptance testing by certified acceptance test technicians for some systems) and CALGreen (Part 11) requirements.
- Washington: Washington State Energy Code, Commercial Provisions, including commissioning and controls functional testing on many alterations. Seattle adds its own energy code amendments.
- Gaps: lighting controls acceptance testing, mechanical controls programming, commissioning agent coordination and reports at closeout.

## Using this file

- In `estimate`: add specialty tests, certifications, and agency reviews as line items with durations.
- In `sub-roster`: add the required license class and certifications to the prequal for that trade on this job.
- In `submittal-log`: add deferred submittals and preapproved product requirements.
- In `closeout`: add acceptance tests, certifications, and agency sign-offs.

## Official sources to check

- California CSLB license lookup: cslb.ca.gov
- Washington L&I Verify a Contractor, electrical, plumbing, elevator programs: lni.wa.gov
- California Title 24 and Energy Code: dgs.ca.gov/BSC and energy.ca.gov
- Washington State Building Code Council: sbcc.wa.gov
- NFPA codes: nfpa.org; ASME A17.1: asme.org; USP: usp.org
