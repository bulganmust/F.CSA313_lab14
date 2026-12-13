# Ажил 5 — AI data quality review
AI: Gemini
Model: Gemini (exact model not displayed)
Date: 2026-12-14

## Prompt and input
You are a data quality QA engineer.

Analyze the supplied DATA_DICTIONARY.md and the
first 10 synthetic records of staff.csv.

Identify data quality rules for:

1. Uniqueness
2. Completeness
3. Validity
4. Consistency
5. Accuracy
6. Timeliness

For each rule provide:
- Rule ID
- Field
- Validation condition
- Quality dimension
- Source specification

Do not invent requirements.
Identify ambiguous requirements separately.
Explain Cyrillic and Latin lookalike detection.
Avoid counting the same missing value twice.
Do not generate Python code.

=== DATA DICTIONARY ===
# Өгөгдлийн толь — `staff.csv` (Лаб 14, Ажил 5)

Энэ бол датасетийн **спецификаци**. Таны шалгах дүрэм бүр эндээс гарна. Толинд
тодорхой заагаагүй зүйлийг өөрөө таамаглаж зөрчил гэж тоолохгүй. Эргэлзээтэй
зүйлээ README-ийн "Тодруулах асуулт" хэсэгт бич.

- **Эх сурвалж:** их сургуулийн ажилтны жагсаалт. Бүх утга **ЗОХИОМОЛ**.
- **Хүчинтэй огноо (as-of):** `2026-09-01`
- **Мөрийн дугаар:** файлын мөрийн дугаар. Толгой мөр = 1, эхний өгөгдлийн мөр = 2.
- **Лавлах файл:** `units.csv` (`unit_id` → `unit_name`)

| Талбар | Заавал | Дүрэм |
|---|---|---|
| `staff_id` | тийм | `S` + 5 орон. Нэг хүнд нэг ID: ижил ID өөр овог/нэртэй хүнд олгогдож болохгүй |
| `lastname` | тийм | Овог. Зөвхөн кирилл үсэг (зураас `-` зөвшөөрнө). Эхэнд, төгсгөлд, дотор нь илүү зай байж болохгүй |
| `firstname` | тийм | Нэр. `lastname`-тэй ижил дүрэмтэй |
| `unit_id` | тийм | `units.csv`-д байх ёстой |
| `unit_name` | тийм | `units.csv` дахь тухайн `unit_id`-ийн нэртэй **яг** таарах ёстой |
| `job_title` | тийм | Профессор, Дэд профессор, Ахлах багш, Багш, Туслах багш, Мэргэжилтэн, Ахлах мэргэжилтэн, Нягтлан бодогч, Номын санч, Инженер, Менежер |
| `education` | тийм | Зөвхөн **Бакалавр**, **Магистр**, **Доктор** (яг ийм бичлэгээр) |
| `email` | тийм | Нэг нүдэнд **яг нэг** хаяг, `локал@домэйн.tld` хэлбэртэй |
| `ext_phone` | үгүй | Дотоод утас: яг 4 орон (текст) |
| `room` | үгүй | 3 орон, араас нь нэг кирилл жижиг үсэг байж болно (`304`, `321а`) |
| `hire_date` | тийм | `YYYY-MM-DD`, as-of огнооноос хойш байж болохгүй |
| `updated_at` | тийм | `YYYY-MM-DD`. Бичлэг **2 жилээс** илүү шинэчлэгдээгүй бол (`< 2024-09-01`) хуучирсан гэж тооцно |

## Дутуу утгын тухай тохиролцоо

- Хоосон, зөвхөн зайтай, `-`, `0`, `мэдээлэл байхгүй` гэсэн утгууд бүгд **утгагүй
  (орлуулагч) утга** гэж тооцогдоно. Эдгээр нь **Бүрэн байдлын (Completeness)** зөрчил.
  Анхаар: "байхгүй" гэдэг үг заримдаа гарнаас буруу үсгээр бичигдсэн байдаг.
- Хүчинтэй байдлын (Validity) формат шалгалтыг **утга байгаа үед л** хийнэ. Нэг
  утгыг хоёр хэмжүүрт давхар бүү тоол.

## Давхардлын тухай тохиролцоо

- Бүх талбараараа өмнөх мөртэй ижил мөр бол **доод талын** хуулбар нь зөрчил.
- Нэг `staff_id` өөр хүнд давхар олгогдсон бол **доод талын** мөр нь зөрчил.

## Хэмжүүрүүд (ISO/IEC 25012-оос сонгосон 6)

| Хэмжүүр | Асуулт |
|---|---|
| Uniqueness — давтагдашгүй | Объект бүр нэг л удаа байна уу? |
| Completeness — бүрэн | Шаардлагатай утгууд үнэхээр байна уу? |
| Validity — хүчинтэй | Формат, төрөл, муж зөв үү? |
| Consistency — тогтвортой | Нэг зүйл нэг л янзаар бичигдсэн үү (бичиг үсэг, ангилал, зай)? |
| Accuracy — үнэн зөв | Лавлах өгөгдөлтэй тулгахад таарч байна уу? |
| Timeliness — цаг үеийн | Шийдвэр гаргахад хангалттай шинэ үү? |

=== FIRST 10 RECORDS ===
staff_id,lastname,firstname,unit_id,unit_name,job_title,education,email,ext_phone,room,hire_date,updated_at
S10001,Мишээл,Оюунчимэг,U10,Номын сан,Ахлах мэргэжилтэн,Магистр,oyuunchimeg.m@example.edu,1321,430,2002-04-16,2025-09-28
S10002,Золзаяа,Цолмон,U03,Мэдээллийн системийн тэнхим,Профессор,Доктор,tsolmon.z@example.edu,9224,432,1999-10-17,2026-05-15
S10003,Батжаргал,Одгэрэл,U04,Математикийн тэнхим,Багш,Бакалавр,odgerel.b@example.edu,5723,223б,2013-02-01,2025-09-02
S10004,Нарантуяа,Ганзориг,U08,Санхүүгийн алба,Менежер,Магистр,ganzorig.n@example.edu,7488,513,2026-04-02,2026-04-13
S10005,Алтанцэцэг,Эрдэнэ,U01,Компьютерийн ухааны тэнхим,Багш,Доктор,erdene.a@example.edu,3553,119,2021-07-07,2025-10-06
S10006,Баярмаа,Нямдорж,U03,Мэдээллийн системийн тэнхим,Дэд профессор,Доктор,nyamdorj.b@example.edu,2089,404а,2014-01-16,2025-09-22
S10007,Нямдорж,Энхтуяа,U11,Мэдээллийн технологийн төв,Мэргэжилтэн,Магистр,enkhtuyaa.n@example.edu,6860,533,2024-05-05,2026-06-11
S10008,Батжаргал,Лхагва,U09,Хүний нөөцийн алба,Нягтлан бодогч,Магистр,lkhagva.b@example.edu,5812,213а,2020-02-06,2026-05-01
S10009,Золзаяа,Батжаргал,U09,Хүний нөөцийн алба,Ахлах мэргэжилтэн,Бакалавр,batjargal.z@example.edu,5388,124,2011-09-19,2025-10-16
S10010,Бат,Пүрэв,U06,Хэл шинжлэлийн тэнхим,Дэд профессор,Магистр,purev.b@example.edu,1652,127,2009-11-25,2026-07-06

## AI response
1. Data Quality Rules
1. Uniqueness
Rule ID: UNQ-001

Field: All fields (staff_id through updated_at)

Validation condition: No row may be an exact duplicate of a preceding row across all columns. If an identical row occurs, the lower (subsequent) duplicate row is flagged as a violation.

Quality dimension: Uniqueness

Source specification: "Бүх талбараараа өмнөх мөртэй ижил мөр бол доод талын хуулбар нь зөрчил." (Section: Давхардлын тухай тохиролцоо)

Rule ID: UNQ-002

Field: staff_id (evaluated alongside lastname and firstname)

Validation condition: A single staff_id must belong to only one person. If the same staff_id appears on a subsequent row with a different lastname and/or firstname, the lower (subsequent) row is flagged as a violation.

Quality dimension: Uniqueness

Source specification: "Нэг хүнд нэг ID: ижил ID өөр овог/нэртэй хүнд олгогдож болохгүй" (Field table: staff_id) and "Нэг staff_id өөр хүнд давхар олгогдсон бол доод талын мөр нь зөрчил." (Section: Давхардлын тухай тохиролцоо)

2. Completeness
Rule ID: CMP-001

Field: staff_id, lastname, firstname, unit_id, unit_name, job_title, education, email, hire_date, updated_at

Validation condition: Mandatory fields (Заавал = тийм) must contain a substantive value and must not be empty, whitespace-only, or any placeholder string (-, 0, мэдээлэл байхгүй, or keyboard-typo variants of "байхгүй").

Quality dimension: Completeness

Source specification: Заавал = тийм in the field specification table and "Хоосон, зөвхөн зайтай, -, 0, мэдээлэл байхгүй гэсэн утгууд бүгд утгагүй (орлуулагч) утга гэж тооцогдоно. Эдгээр нь Бүрэн байдлын (Completeness) зөрчил." (Section: Дутуу утгын тухай тохиролцоо)

3. Validity
(Note: Validity checks are evaluated only after a field passes the Completeness check; missing or placeholder values are excluded from Validity rules to avoid double-counting.)

Rule ID: VAL-001

Field: staff_id

Validation condition: Value must start with uppercase S followed by exactly 5 digits (e.g., S10001).

Quality dimension: Validity

Source specification: "S + 5 орон" (Field table: staff_id)

Rule ID: VAL-002

Field: lastname

Validation condition: Value must contain only Cyrillic letters and optional hyphens (-), with no digits, Latin characters, symbols, or extra whitespace.

Quality dimension: Validity

Source specification: "Зөвхөн кирилл үсэг (зураас - зөвшөөрнө)." (Field table: lastname)

Rule ID: VAL-003

Field: firstname

Validation condition: Value must contain only Cyrillic letters and optional hyphens (-), with no digits, Latin characters, symbols, or extra whitespace.

Quality dimension: Validity

Source specification: "lastname-тэй ижил дүрэмтэй" (Field table: firstname)

Rule ID: VAL-004

Field: job_title

Validation condition: Value must exactly match one of the 11 permitted domain titles: Профессор, Дэд профессор, Ахлах багш, Багш, Туслах багш, Мэргэжилтэн, Ахлах мэргэжилтэн, Нягтлан бодогч, Номын санч, Инженер, Менежер.

Quality dimension: Validity

Source specification: Allowed domain list in Field table: job_title

Rule ID: VAL-005

Field: education

Validation condition: Value must exactly match one of the 3 permitted degree strings (case-sensitive): Бакалавр, Магистр, Доктор.

Quality dimension: Validity

Source specification: "Зөвхөн Бакалавр, Магистр, Доктор (яг ийм бичлэгээр)" (Field table: education)

Rule ID: VAL-006

Field: email

Validation condition: Cell must contain exactly one email address matching the format local@domain.tld (no multiple/comma-separated addresses or missing @/TLD).

Quality dimension: Validity

Source specification: "Нэг нүдэнд яг нэг хаяг, локал@домэйн.tld хэлбэртэй" (Field table: email)

Rule ID: VAL-007

Field: ext_phone

Validation condition: When populated (non-empty and not a placeholder), value must consist of exactly 4 numeric digits stored as text.

Quality dimension: Validity

Source specification: "Дотоод утас: яг 4 орон (текст)" (Field table: ext_phone)

Rule ID: VAL-008

Field: room

Validation condition: When populated (non-empty and not a placeholder), value must consist of 3 digits optionally followed by a single lowercase Cyrillic letter (e.g., 304, 321а).

Quality dimension: Validity

Source specification: "3 орон, араас нь нэг кирилл жижиг үсэг байж болно (304, 321а)" (Field table: room)

Rule ID: VAL-009

Field: hire_date

Validation condition: Value must be a valid calendar date formatted strictly as YYYY-MM-DD, and must be less than or equal to the as-of date (2026-09-01).

Quality dimension: Validity

Source specification: "YYYY-MM-DD, as-of огнооноос хойш байж болохгүй" and "Хүчинтэй огноо (as-of): 2026-09-01"

Rule ID: VAL-010

Field: updated_at

Validation condition: Value must be a valid calendar date formatted strictly as YYYY-MM-DD.

Quality dimension: Validity

Source specification: "YYYY-MM-DD" (Field table: updated_at)

4. Consistency
Rule ID: CNS-001

Field: lastname, firstname

Validation condition: Text must contain no leading spaces, no trailing spaces, and no multiple consecutive internal spaces (e.g., "  Бат" or "Бат  болд").

Quality dimension: Consistency

Source specification: "Эхэнд, төгсгөлд, дотор нь илүү зай байж болохгүй" (Field table: lastname, firstname) and ISO/IEC 25012 Consistency definition ("Нэг зүйл нэг л янзаар бичигдсэн үү (бичиг үсэг, ангилал, зай)?")

Rule ID: CNS-002

Field: lastname, firstname, room

Validation condition: Characters intended to be Cyrillic must use true Cyrillic Unicode code points rather than visually identical Latin homoglyphs (mixed-script inconsistency).

Quality dimension: Consistency

Source specification: "Зөвхөн кирилл үсэг" (lastname/firstname), "нэг кирилл жижиг үсэг" (room), and ISO/IEC 25012 Consistency definition ("бичиг үсэг, ангилал, зай").

5. Accuracy
Rule ID: ACC-001

Field: unit_id

Validation condition: Every populated unit_id must exist in the reference dataset units.csv.

Quality dimension: Accuracy

Source specification: "units.csv-д байх ёстой" (Field table: unit_id) and ISO/IEC 25012 Accuracy definition ("Лавлах өгөгдөлтэй тулгахад таарч байна уу?")

Rule ID: ACC-002

Field: unit_name (evaluated alongside unit_id)

Validation condition: The unit_name value must match the exact unit_name mapped to that unit_id in units.csv.

Quality dimension: Accuracy

Source specification: "units.csv дахь тухайн unit_id-ийн нэртэй яг таарах ёстой" (Field table: unit_name)

6. Timeliness
Rule ID: TIM-001

Field: updated_at

Validation condition: Valid updated_at dates must be on or after 2024-09-01 (i.e., not older than 2 years prior to the as-of date 2026-09-01). Records with updated_at earlier than 2024-09-01 are flagged as stale/outdated.

Quality dimension: Timeliness

Source specification: "Бичлэг 2 жилээс илүү шинэчлэгдээгүй бол (< 2024-09-01) хуучирсан гэж тооцно" (Field table: updated_at)

2. Observations on the First 10 Synthetic Records (staff.csv)
Across rows 2–11 (S10001 through S10010), all 10 records pass every standalone format, completeness, uniqueness, and timeliness check (S + 5 digits, pure Cyrillic names without extra spaces, valid allowed enumerations for job_title and education, single local@domain.tld emails, 4-digit ext_phone, valid room formats including 223б, 404а, 213а, hire_date on or before 2026-09-01, and updated_at between 2025-09-02 and 2026-07-06). Referential accuracy (unit_id and unit_name) requires cross-checking against units.csv, which was not supplied in the input.

3. Ambiguous Requirements (Clarification Questions)
Per the data dictionary instructions, requirements not explicitly defined in the specification are separated here rather than invented as validation failures:

Optional Fields with Placeholder Values (ext_phone, room): Both fields have Заавал = үгүй (not mandatory), yet the "Missing Value Agreement" states that empty strings, spaces, -, 0, and мэдээлэл байхгүй are treated as meaningless placeholder values and counted as Completeness violations. Does putting - or 0 in an optional field (ext_phone or room) count as a Completeness violation, or should optional fields only be left blank when absent?

Duplicate Person with Different staff_id: UNQ-002 explicitly prohibits the same staff_id being assigned to two different people (lastname/firstname), and UNQ-001 prohibits full-row duplicates. However, the specification does not state whether two rows with different staff_ids (or different emails) belonging to the same lastname + firstname (or same email) constitute a uniqueness violation or represent distinct employees who share a name.

Future updated_at Relative to as-of Date (2026-09-01) or hire_date: The spec states hire_date cannot be after 2026-09-01 and updated_at cannot be earlier than 2024-09-01, but does not explicitly state whether updated_at later than 2026-09-01 or updated_at earlier than hire_date is invalid.

Email-to-Name Alignment and Domain Rules: In the first 10 records, emails follow firstname.firstletteroflastname@example.edu (e.g., oyuunchimeg.m@example.edu), and email is local@domain.tld. The spec does not state whether specific domains (like @example.edu) are mandatory, whether uppercase letters are permitted in email, or whether the email local part must match the employee's name.

Leading Zeros in ext_phone and room: ext_phone is defined as "4 digits (text)" and room as "3 digits + optional lowercase Cyrillic letter". It is unclear whether leading zeros (e.g., 0123 or 004) are permitted or if room numbers must start with 1–9.

Typo Variants of "мэдээлэл байхгүй": The specification notes that "байхгүй" may be misspelled due to keyboard typos, without enumerating the exact accepted patterns or Levenshtein threshold for distinguishing a placeholder typo from an invalid string.

4. Cyrillic and Latin Lookalike (Homoglyph) Detection
In Unicode, several Cyrillic and Latin characters share identical or near-identical visual glyphs while occupying completely different code point blocks (U+0400–U+04FF for Cyrillic vs. U+0041–U+007A for Basic Latin):

Uppercase pairs: А (U+0410) vs. A (U+0041), В (U+0412) vs. B (U+0042), Е (U+0415) vs. E (U+0045), К (U+041A) vs. K (U+004B), М (U+041C) vs. M (U+004D), Н (U+041D) vs. H (U+0048), О (U+041E) vs. O (U+004F), Р (U+0420) vs. P (U+0050), С (U+0421) vs. C (U+0043), Т (U+0422) vs. T (U+0054), Х (U+0425) vs. X (U+0058).

Lowercase pairs: а (U+0430) vs. a (U+0061), е (U+0435) vs. e (U+0065), о (U+043E) vs. o (U+006F), р (U+0440) vs. p (U+0070), с (U+0441) vs. c (U+0063), у (U+0443) vs. y (U+0079), х (U+0445) vs. x (U+0078).

How detection works in QA:

Unicode Block / Script Inspection: Rather than trusting visual inspection, every character in Cyrillic-only fields (lastname, firstname, the trailing letter in room, and enumerated fields like education or job_title) is evaluated by its Unicode code point range.

Expected Script Enforcement:

For lastname and firstname, every character must fall within the Cyrillic Unicode block (including Mongolian-specific Cyrillic letters Ө/ө U+04E8/U+04E9 and Ү/ү U+04AE/U+04AF) or equal ASCII hyphen (U+002D). Any character in the Basic Latin block (U+0041–U+005A, U+0061–U+007A)—such as a Latin a inside "Бат" or a Latin o inside "Оюунчимэг"—is flagged immediately.

For room, if a 4th character is present, it must specifically fall in the lowercase Cyrillic code point range (U+0430–U+044F, U+0451, U+04E9, U+04AF), catching cases like 404a (Latin a, U+0061) instead of 404а (Cyrillic а, U+0430).

Conversely, in staff_id (prefix S, U+0053) and email, Cyrillic homoglyphs like Cyrillic С (U+0421) or Cyrillic е (U+0435) are detected because they fall outside the required ASCII/Basic Latin range.

5. Avoiding Double-Counting of Missing Values
To ensure a single defective cell is never counted twice across quality dimensions, validation executes in a gated two-stage pipeline:

Stage 1 — Completeness Gate: Every cell is first tested against the missing/placeholder set ("", whitespace-only, "-", "0", "мэдээлэл байхгүй", and typo variants). If a mandatory field matches any of these conditions, it is recorded exclusively as a Completeness violation (CMP-001).

Stage 2 — Conditional Downstream Checks (Validity, Consistency, Accuracy, Timeliness): Rules VAL-*, CNS-*, ACC-*, and TIM-* execute only on cells that passed Stage 1 (i.e., cells containing an actual non-placeholder value). For example, if hire_date contains "-" or "0", or ext_phone contains "0", it fails Stage 1 under Completeness and is skipped by VAL-009 (YYYY-MM-DD date format) and VAL-007 (4-digit format), preventing the same value from inflating both Completeness and Validity defect counts.