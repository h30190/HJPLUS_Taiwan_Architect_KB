---
type: Skill
name: class-d-hazardous-workplace-review
description: "This skill should be used when deciding whether a Taiwan construction project is a Class D hazardous workplace (丁類危險性工作場所), when to apply for labor inspection review, and which documents to submit. It covers the six thresholds (building height 80 m, bridge spans, compressed-air work, tunnels, excavation 18 m and 500 m2, formwork shoring 7 m and 330 m2), how each dimension is measured, the 30-day filing deadline counted from the first hazardous operation, signed drawings and calculations, the safety assessment team, review outcomes, and method changes after approval. Trigger words: 丁類、丁類危險性工作場所、危險性工作場所審查、勞動檢查機構審查、施工安全評估、施工計畫書送審、開挖深度18公尺、模板支撐7公尺、建築物高度80公尺。"
license: CC-BY-SA-4.0
compatibility: claude-code,opencode,agent-skills
sources:
  - id: labor-inspection-act
    resource: https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=N0070001
    title: 勞動檢查法（§26、§34）
    last_modified: 2020-06-10
  - id: review-regulations
    resource: https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=N0070019
    title: 危險性工作場所審查及檢查辦法（§2、§4、§17～§20）
    last_modified: 2020-07-17
  - id: review-guidelines
    resource: https://laws.mol.gov.tw/FLAW/FLAWDAT0202.aspx?id=FL098275
    title: 勞動檢查機構辦理丁類危險性工作場所審查注意事項
    last_modified: 2024-01-18
  - id: review-guidelines-annexes
    resource: https://www.rootlaw.com.tw/LawArticle.aspx?LawID=A040290071015300-1130118
    title: 同上注意事項之附件一、四、六（植根法律網轉載）
    last_modified: 2024-01-18
  - id: btr-dc
    resource: https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=D0070115
    title: 建築技術規則建築設計施工編（§1 第 9 款、第 10 款）
    last_modified: 2026-02-23
  - id: construction-safety-standards
    resource: https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=N0060014
    title: 營造安全衛生設施標準（§40、§131）
    last_modified: 2026-06-30
  - id: firm-class-d-records
    resource: urn:firm-internal:class-d-review-records
    title: 營造廠內部丁類送審往來文件（開會通知、審查意見回覆、合格函）—— 專案識別資訊與人名已去識別化
    last_modified: 2026-12-22
metadata:
  audience: architects
  region: taiwan
  class: C
  status: unverified
  data-currency: "2026-12-22"
---

# Class D Hazardous Workplace Review (丁類危險性工作場所審查)

## Overview

Taiwan's Labor Inspection Act bars an employer from letting workers operate in a listed hazardous
workplace until the labor inspection agency (勞動檢查機構) has approved it (§26).[^labor-inspection-act]
Large construction works form Class D (丁類). This skill decides whether a project is Class D, sets the
filing deadline, and lists the submission.

Article text was transcribed by an AI from the official sites on 2026-12-22 and has **not** been
re-checked by a person, so `metadata.status` is `unverified`. Re-verify numbers before quoting them.

**Division of labor:**

- This skill = labor-safety review of the workplace before work starts.
- [height-ratio-front-road-review](../../../../建築法規/建築技術規則/建築設計施工編/高度比與面前道路認定/height-ratio-front-road-review/SKILL.md)
  = zoning-side height checks for the building permit.
- [public-works-quality-library](../../../../公共工程/公共工程品質資料庫/public-works-quality-library/SKILL.md)
  = public works quality forms and general occupational safety references.

## Execution Steps

1. Collect the building height, deepest excavation level, total excavation area, and the shoring height
   and area of each floor.
2. Measure each value by the definitions in Section 2. Do not take the overall drawing height as is.
3. Test all six thresholds in Section 1. One match is enough.
4. Find the earliest hazardous operation in Section 3 and count back 30 days.
5. List the signed drawings and the two reports in Section 4.
6. State what is still unknown, and tell the user to confirm with the local inspection agency.

## Section 1: Thresholds

Review regulations §2(4).[^review-regulations] Any one row makes the project Class D.

| # | Work | Threshold |
|---|---|---|
| 1 | Building | Building height ≥ 80 m |
| 2 | Bridge | Pier span ≥ 75 m (single-span), or ≥ 50 m (multi-span) |
| 3 | Compressed-air work (壓氣施工) | Any use |
| 4 | Tunnel | Length ≥ 1,000 m, or a shaft that needs excavation ≥ 15 m |
| 5 | Excavation | Depth ≥ 18 m **and** area ≥ 500 m² |
| 6 | Formwork shoring (模板支撐) | Height ≥ 7 m **and** area ≥ 330 m² |

## Section 2: How to Measure

Review guidelines 1.1, 1.5 and 1.6.[^review-guidelines]

| Value | Definition |
|---|---|
| Building height | From the base ground level to the highest part, per Building Technical Regulations, Design & Construction volume §1(9) |
| Excavation depth | Vertical distance from ground surface to the **deepest** point of the excavation |
| Excavation area | Total horizontal projection of the excavation |
| Shoring height | From the ground or slab that carries the shoring to the **underside of the formwork** |
| Shoring area (building) | Total on the **same floor** |

Rooftop projections (屋頂突出物) under §1(10)(1), such as stair and elevator housings, are excluded from
building height when both conditions hold:[^btr-dc]

- Height ≤ 6 m, or ≤ 9 m if an elevator reaches the roof.
- Total projected area ≤ 15% of the building area for high-rise buildings, or ≤ 12.5% for others.
  Where that is under 25 m², 25 m² is allowed.

§1(9) has further exclusions for water tanks, parapets and sloped roofs. Read the article when the height
is close to 80 m.

## Section 3: Deadline

File at least 30 days before workers start (§4).[^review-regulations] The start is the first hazardous
operation in the review guidelines, **not** the day the building reaches the threshold.[^review-guidelines]

| Class D reason | Hazardous operation starts at |
|---|---|
| Building ≥ 80 m | Retaining works (guide trench, diaphragm wall, piles), excavation, bracing, foundation or basement work |
| Excavation ≥ 18 m and ≥ 500 m² | Retaining works, excavation, bracing or foundation work |
| Shoring ≥ 7 m and ≥ 330 m² | Work on the shoring base (slab, bracket or support platform) |

- The agency replies in writing within 30 days of accepting the application, unless the delay is the
  applicant's fault (§19).
- Working targets in guideline 4.6: first check in 10 days, review meeting in 21 days, notice 7 days after.
- If documents are incomplete, the clock starts when they are complete (guideline 3.1). Treat 30 days as
  the legal minimum, not as the expected time to approval.

## Section 4: Submission

§17: application form (格式四), signed documents, and **three copies** each of the construction plan
(施工計畫書) and the safety assessment report (施工安全評估報告書).[^review-regulations]

**Signed drawings** listed in Annex 1 of the guidelines:[^review-guidelines-annexes]

| Drawing | Building ≥ 80 m | Deep excavation | High shoring |
|---|:---:|:---:|:---:|
| Work platform and scaffold drawings + calculations | ✓ | ✓ | |
| Open-cut retaining and bracing drawings + calculations | ✓ | ✓ | |
| Formwork shoring drawings + calculations | ✓ | ✓ | ✓ |
| Support drawings below material storage | ✓ | ✓ | ✓ |
| Formwork removal schedule | ✓ | ✓ | ✓ |

**Signatories**: the safety assessor (施工安全評估人員), plus the full-time engineer (專任工程人員), a relevant
licensed professional engineer or a practicing architect. The latter group signs only for safety
facilities that involve professional engineering.

**Construction plan**: project outline with site and soil survey, safety and health management plan, and
work plan per work item.

**Safety assessment report**: preliminary hazard analysis, work procedure analysis, preliminary disaster
analysis, basic item review, specific disaster assessment, and the procedure for method changes. A
planning-stage risk assessment report under 「營造工程風險評估技術指引」 may replace it (Annex 1 note).

**Assessment team** (§18): workplace manager, safety assessor, full-time engineer, safety and health
personnel, and operation supervisors including those of subcontractors. The agency calls them to the review
meeting. BIM may support the briefing (guideline 4.2).

## Section 5: After the Review

| Case | Rule |
|---|---|
| Outcome | 合格 (approved), 補正再審 (correct and review again) or 不合格 (rejected) — guideline 4.5 |
| Staged filing | Allowed for complex, long or variable works **after the agency agrees** (§17). File each stage before its work starts |
| Method change | Re-assess the changed part, take preventive measures, update both documents and keep records (§20). Annex 6 examples: bottom-up ↔ top-down, diaphragm wall ↔ piles, internal bracing ↔ ground anchors |
| Employer replaced | Re-assess and apply, or assume the approval in writing with a transfer letter from the original applicant (guideline 2.2) |
| Not built as approved | Approval may be repealed (廢止). False documents lead to revocation (撤銷) — guideline 4.7 |

## Section 6: Field Experience (practice, not law)

From internal filing records of six staged reviews on three super-high-rise projects in the Taipei area,
2018–2025, two inspection agencies, de-identified.[^firm-class-d-records] The sample is small. Use it for
scheduling and self-checks only.

| Review | Filing to correction notice | Preparing corrections | Corrections to approval | Total |
|---|---:|---:|---:|---:|
| 1 | 17 days | 4 days | 3 days | 24 days |
| 2 | no record | no record | no record | 44 days |
| 3 | 28 days | 22 days | 7 days | 57 days |
| 4 | 34 days | 18 days | 28 days (second meeting) | 80 days |
| 5 | 21 days | 185 days | 4 days | 210 days |

- Calendar days between letter dates. Review 2 uses the dates stated in the project's construction plan.
  The sixth review has a correction notice but no approval date on file, so it is not in the table.
- In all five reviews with a result letter on file, the first result was 補正再審. None passed on the first
  filing.
- The first round took 17–34 days. Written corrections were approved in 3–7 days. Review 4 needed a second
  meeting and took 28 days.
- Preparing corrections varied most, 4 to 185 days. One agency set a limit of 21 days after receipt. One
  letter said that a late reply is returned and must be filed again.
- In review 4, 20 of the 34 first comments were still open after the first correction. Common causes were
  missing materials and dimensions, missing drawings, and text-only replies.
- One filing was returned without review. A joint venture must file through its representative company with
  the company seals, and stages must match the staged-filing consent letter.
- Review 5 waited on tower crane and construction hoist calculations, completed over five months after the
  meeting. The causal link is an inference from file dates.
- Suggested planning value: 80 days from filing to approval (four of five reviews were within 80 days), more
  if those calculations are not ready.

**Frequent comments** (five of the reviews, 175 first-round comments, grouped by theme):

| Theme | Typical request |
|---|---|
| Scope | Delete items outside this stage. The two agencies differ on equipment such as escalators, so follow the consent letter |
| Drawings | Replace cartoons and sketches with shop drawings: frame, number, scale, material, size, spacing, connections |
| Step drawings | Steel and tower crane erection and removal, step by step, with people, machines and protection |
| Engineer's booklet | Separate A3 booklet of temporary works drawings, check sheets and calculations, with page references |
| Attendance and staffing | The employer attends the meeting, the client cannot stand in; each operation supervisor has a deputy |
| Accident cases | Cases that match this stage, each with cause, project measure and page |
| Steel and decking | Fall protection while laying deck; when safety nets go up and come down |
| Tower cranes | Collision control, erection timing drawings, calculations for wind, earthquake and the host structure |
| Construction hoists | Tie positions and calculations, pit slab strengthening, erection risk assessment |
| Falling objects | Strength of the safety passage, protection on the street side |
| Coordination organization | Consistent meeting frequency, complete chart, real subcontractor selection rules |
| Checklists | Match the actual work and carry the calculated sizes, so the site can check them |
| Hot work | Permit covers all spark-producing work, not only welding; lithium battery storage and charging |
| Worker care | Rest area location and number, heat hazard, procedure for sick workers |
| Text | Wrong legal citations, typos, accident cases copied from other projects |

In the reply table, state what was changed for each comment. A bare page reference was rejected.

Facilities promised in the plan become obligations after approval, and also procurement items with a cost.

## Worked Example

Fictional figures, for the method only.

- Ground to roof slab 78.5 m. Stair and elevator housing 8.5 m high, elevator reaches the roof, projected
  area 10% of the building area. 8.5 ≤ 9 m and 10% is under both area limits, so it is excluded.
  Building height = 78.5 m < 80 m → threshold 1 not met.
- Excavation 19.2 m at the deepest pit, 2,400 m². 19.2 ≥ 18 and 2,400 ≥ 500 → **threshold 5 met**.
- Lobby shoring 8.2 m high, 210 m² on that floor. 210 < 330 → threshold 6 not met.

Result: Class D through threshold 5. Guide trench work planned for 2027-05-10 → file no later than
2027-04-10 (30 days counted back; the agency decides how days are counted). Add time for corrections.

## Common Pitfalls

### Pitfall: filing before the superstructure instead of before the diaphragm wall
- **Severity**: 🔴 rejection risk
- **When it bites**: master schedule
- **Wrong**: treating "≥ 80 m" as a stage the building reaches
- **Right**: approval is needed before retaining works start (guideline 1.1)

### Pitfall: treating the supervisor's approval as permission to start
- **Severity**: 🔴 rejection risk
- **When it bites**: shop drawings approved, materials on site
- **Wrong**: starting on the supervising architect's approval alone
- **Right**: the inspection agency must also approve (Labor Inspection Act §26). §34 sets imprisonment up
  to 3 years, detention, and/or a fine up to NT$150,000, and the company is fined too

### Pitfall: quoting the old thresholds
- **Severity**: 🔴 rejection risk
- **When it bites**: reusing an old plan or an old online manual
- **Wrong**: 50 m building, 15 m excavation, 100 m² shoring (2015 edition of the guidelines)
- **Right**: 80 m, 18 m, 330 m² (review regulations §2)

### Pitfall: using raft level as excavation depth
- **Severity**: 🔴 rejection risk
- **When it bites**: first screening
- **Wrong**: ignoring elevator pits and sumps
- **Right**: measure to the deepest point (guideline 1.5)

### Pitfall: assuming no signature is needed below the Class D thresholds
- **Severity**: 🟡 rework risk
- **When it bites**: shoring and work platforms
- **Wrong**: skipping calculations because the site is not Class D
- **Right**: signature duties are separate. Work platforms (施工構臺) need design and signature with no height
  threshold in the text (§40). Shoring that does not meet both 7 m and 330 m² may be designed by an
  assigned person, but still needs signed calculations and drawings
  (§131)[^construction-safety-standards]

## AI Design Check Table

Values here are `unverified`, so no row returns ERROR.

| Check | Condition | AI Action |
|---|---|---|
| Class D by height | Building height ≥ 80 m | WARNING: likely Class D, confirm with the agency |
| Class D by excavation | Depth ≥ 18 m and area ≥ 500 m² | WARNING: likely Class D, confirm with the agency |
| Class D by shoring | Height ≥ 7 m and same-floor area ≥ 330 m² | WARNING: likely Class D, confirm with the agency |
| Near a threshold | Height 75–80 m, or depth 16–18 m (screening margin chosen for this skill, not a legal value) | WARNING: re-measure by Section 2 |
| Schedule | Less than 30 days between filing and the first hazardous operation | WARNING: conflicts with §4 |
| Schedule margin | 30–80 days between filing and the first hazardous operation | WARNING: legal, but short against Section 6 field records |

## Data Currency

- Sources: review regulations amended 2020-07-17; Labor Inspection Act amended 2020-06-10; guidelines
  dated 2024-01-18.
- Transcribed: 2026-12-22 from law.moj.gov.tw and laws.mol.gov.tw. Annexes 1, 4 and 6 of the guidelines were
  read on a private mirror (rootlaw.com.tw).
- Volatility: MEDIUM. §2 was amended in 2015, 2016, 2017 and 2020.

## To Verify

- [ ] Human check of every number against the official text, then upgrade `metadata.status`.
- [ ] Official annexes 14, 15 and 16 of the review regulations (ODT files) were not read. The report
      contents above come from Annex 1 of the guidelines.
- [ ] Local practice of each inspection agency. No public statistics on common corrections were found.
- [ ] Section 6 covers six reviews in the Taipei area only. Other cities, bridges and tunnels are missing.
- [ ] A 2025 meeting notice from the Taipei City Labor Inspection Office (臺北市勞動檢查處) requires a BIM plan in
      the review for private buildings ≥ 80 m, extended from 2026-01-01 to excavation ≥ 18 m. No public notice
      was found. Confirm with the office.
- [ ] An approval letter from the same office asks for online notice 3 days before each major hazardous
      operation. Follow the letter received for the project.

## MCP Tool Examples

The building-code tools cover the height definition. Check labor-safety articles on law.moj.gov.tw.

```python
taiwan-building-code_search_building_code(query="建築物高度 屋頂突出物 不計入", limit=10)
taiwan-building-code_search_building_interpretations(query="屋頂突出物 高度 計算")
```

## Related Skills

- [regulation-currency-check](../../../../建築顧問方法論/法規時效性查證/regulation-currency-check/SKILL.md) — how to
  re-verify the thresholds before quoting them
- [public-works-quality-library](../../../../公共工程/公共工程品質資料庫/public-works-quality-library/SKILL.md) — quality
  and safety forms used together with the construction plan
- [height-ratio-front-road-review](../../../../建築法規/建築技術規則/建築設計施工編/高度比與面前道路認定/height-ratio-front-road-review/SKILL.md) —
  the other place where building height is measured

[^labor-inspection-act]: 勞動檢查法 §26、§34，全國法規資料庫，查證日期 2026-12-22。
[^review-regulations]: 危險性工作場所審查及檢查辦法 §2、§4、§17～§20，全國法規資料庫，查證日期 2026-12-22。
[^review-guidelines]: 勞動檢查機構辦理丁類危險性工作場所審查注意事項，勞動部勞動法令查詢系統，查證日期 2026-12-22。
[^review-guidelines-annexes]: 同上注意事項附件一、四、六，植根法律網，查證日期 2026-12-22。
[^btr-dc]: 建築技術規則建築設計施工編 §1 第 9 款、第 10 款，全國法規資料庫，查證日期 2026-12-22。
[^construction-safety-standards]: 營造安全衛生設施標準 §40、§131，全國法規資料庫，查證日期 2026-12-22。
[^firm-class-d-records]: 營造廠內部丁類送審往來文件，已去識別化、不公開；屬實務慣例而非成文規定，整理日期 2026-12-22。
