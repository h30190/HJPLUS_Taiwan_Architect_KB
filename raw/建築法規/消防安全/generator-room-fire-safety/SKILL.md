---
type: Skill
name: generator-room-fire-safety
description: "This skill should be used when reviewing the architectural and MEP designs of a generator room, specifically checking the fuel tank capacity, maintenance clearances, and ventilation requirements according to Taiwan fire safety interpretations. Trigger words: 發電機房檢討、燃料油箱容量、維修淨空、通風量。"
license: CC-BY-SA-4.0
sources:
  - id: moi-1100824408
    resource: https://law.nfa.gov.tw/GNFA/OnebarList.aspx?kw=1100824408
    title: 內政部 110 年 7 月 6 日內授消字第 1100824408 號函，提案三決議（發電機室所需空間、換氣設備）
    last_modified: 2021-07-06
  - id: moi-2009-diesel-tank
    resource: https://law.nfa.gov.tw/GNFA/OnebarList.aspx?kw=8774756
    title: 內政部 98 年 2 月 9 日內授消字第 0980820938 號函（發電機燃料儲槽）
    last_modified: 2009-02-09
metadata:
  class: C
  status: unverified
  data-currency: "2026-12-28"
---

# Generator Room Fire Safety & Fuel Tank Capacity

## Context & Purpose
This skill encodes the Ministry of the Interior (內政部) interpretation letter on rooms for generators that serve as the emergency power source of fire safety equipment, focusing on fire compartments, maintenance clearances, exhaust routing, and fuel tank capacity.

- **Cite**: 內政部 110 年 7 月 6 日內授消字第 1100824408 號函, resolution on Proposal 3.[^moi-1100824408]
- **Do NOT cite**: 內政部 87 年 10 月 1 日（87）台內消字第 8774756 號函, Proposal 4. The 2021 letter explicitly ended its application. The other proposals of the 1998 letter are not affected by that sentence.
- **Legal weight**: the 2021 letter says plan reviewers 「得依下列各項指導設置」. Present these items as review guidance, not as a statutory mandate.

## Parameters & Thresholds

### 1. Clearances (維護與操作距離)
| Area | Minimum Clearance | Description |
|------|-------------------|-------------|
| Operation Side (前面操作部) | ≧ 1.0 m | Front side of the generator. |
| Maintenance Side (供檢修之面) | ≧ 0.6 m | Sides required for maintenance access. |

### 2. Fuel Tank Capacity (燃料槽容量)
- **Fill Volume**: **90%** of the internal volume (槽內容積).
- **Duration**: The fuel capacity must support continuous operation for **≧ 2 hours**. The letter does not state the load condition.
- **Exception**: This requirement does not apply if there is a main fuel tank (主油槽) supplying the daily/sub fuel tank.
- **Diesel at or above the controlled quantity (管制量)**: the tank must not share a fire compartment with the generator and belongs in a dedicated tank room (儲槽專用室).[^moi-2009-diesel-tank] That letter applies the 1998 Proposal 4 resolution by analogy, which has since ended; no official note on how the two now fit together was found, so confirm with the local fire department.

### 3. Compartment & Ventilation (區劃與通風排氣)
- **Compartment**: When indoors, a space enclosed by walls, floors, and fire doors/windows with a fire rating of **≧ 1 hour**, also meeting Building Equipment volume Articles 7-1, 9, and 102.
- **Ventilation**: Intake and exhaust ducts are dedicated, but may be shared where this does not affect intake or exhaust. Ducts should generally not penetrate fire compartments; if they must, Design & Construction volume Article 85 applies.
- **Engine Exhaust (排氣管)**: Must be dedicated and discharge directly to the outdoors or connect to a chimney. The chimney **cannot** be a general exhaust duct; if shared, it must not cause backflow. Insulate the exhaust pipe.
- **Power Auto-Switch**: Ventilation equipment and room lighting must automatically switch to generator power during an outage.

## Execution Logic for AI
When reviewing a generator room plan:
1. Verify the clearance in front (≧1m) and sides (≧0.6m).
2. Check the fuel tank specification: verify if `tank_volume * 0.9` provides enough fuel for 2 hours of runtime based on the engine's consumption rate.
3. Confirm the generator room is a ≧ 1-hour fire compartment and exhaust pipes are routed outdoors separately.
4. Check the citation: replace any reference to 8774756 Proposal 4 with 1100824408 Proposal 3.

[^moi-1100824408]: 內政部 110 年 7 月 6 日內授消字第 1100824408 號函，提案三決議。https://law.nfa.gov.tw/GNFA/OnebarList.aspx?kw=1100824408 （擷取 2026-12-28）
[^moi-2009-diesel-tank]: 內政部 98 年 2 月 9 日內授消字第 0980820938 號函。https://law.nfa.gov.tw/GNFA/OnebarList.aspx?kw=8774756 （擷取 2026-12-28）
