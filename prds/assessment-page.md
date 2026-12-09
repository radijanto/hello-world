# PRD: Assessment Page — N² Workspace

## TL;DR
A page in N² Workspace for one assessment, which is backed by one Google Form. It lists every student whose response has been pulled into N², with their Class/Section/Hour and their feedback status. Teachers can filter and sort the list, and open the form's response link and editor link in one click. The page only reads data. Other parts of the system ingest responses, map students to sections and change statuses.

## User stories
- **US-1:** As a teacher, I want to see every student who has responded to an assessment, with their section and feedback status, so that I know where each student is without opening Google Forms.
- **US-2:** As a teacher, I want to filter the list by section and by status, so that I can focus on one group of students at a time.
- **US-3:** As a teacher, I want to sort the list by any column, so that I can find students or group them quickly.
- **US-4:** As a teacher, I want quick links to the form's response page and editor, so that I can share or change the assessment without searching Google Drive.

## Status workflow (reference — owned by other systems, read-only here)
| Order | Status | Set when | Set by |
|-------|--------|----------|--------|
| 1 | Handed In | A response is detected and stored in the N² database | Ingestion backend |
| 2 | Ready for Review | AI-generated feedback for the response is complete | AI feedback pipeline |
| 3 | In Progress | The teacher first interacts with the generated feedback | Feedback review UI |
| 4 | Shared | The teacher exports the feedback | Feedback export |

## Functional requirements
| ID | Requirement | Story |
|----|-------------|-------|
| FR-1 | When a teacher opens `/assessments/{id}`, the page must show the assessment title and a table with one row per student who has a stored response to that assessment. | US-1 |
| FR-2 | Each row must show exactly 3 columns: Student Name, the section column, and Status. The values must come from the N² database as of page load. | US-1 |
| FR-3 | The section column's header and the label of its filter must use the teacher's saved label setting ("Class", "Section" or "Hour"). If no setting is saved, they must show "Section". | US-1 |
| FR-4 | Status must show exactly one of the 4 workflow values. A row whose stored status is anything else must not render, and the page must log an error with the response ID. | US-1 |
| FR-5 | A student with no stored section must show "Unassigned" in the section column. | US-1 |
| FR-6 | When the assessment has no stored responses, the table must be replaced by the message "No responses yet." | US-1 |
| FR-7 | The section filter must list "All" (the default), then each distinct section value among this assessment's rows (including "Unassigned" if it appears), sorted A–Z. Choosing a value must show only rows with that section. | US-2 |
| FR-8 | The status filter must list "All" (the default), then the 4 statuses in workflow order. Choosing a status must show only rows with that status. | US-2 |
| FR-9 | When both filters are set, only rows that match both must show. When none match, the table must show "No students match these filters." and a "Clear filters" button that resets both filters to "All". | US-2 |
| FR-10 | Clicking a column header must sort the list by that column in ascending order. Clicking the same header again must switch to descending order. The default sort is Student Name ascending. | US-3 |
| FR-11 | Status must sort in workflow order (Handed In → Ready for Review → In Progress → Shared). Name and section must sort alphabetically, ignoring case. | US-3 |
| FR-12 | Sorting must apply only to the rows the current filters show, and must not reset either filter. | US-2, US-3 |
| FR-13 | The "Handout quick link" panel must show 2 links, "Response link" (the form's `responderUri`) and "Edit form" (`https://docs.google.com/forms/d/{formId}/edit`). Both must open in a new tab. | US-4 |
| FR-14 | When a user who is not the teacher who owns the assessment opens the page, the system must return 403 and show no student data. | US-1 |

## Non-functional requirements
| ID | Requirement (measurable) | Applies to |
|----|--------------------------|------------|
| NFR-1 | The table must render within 2 s at p95 for an assessment with up to 200 responses. | FR-1 |
| NFR-2 | Filtering and sorting must update the table within 200 ms on the client, for up to 200 rows. | FR-7–FR-12 |
| NFR-3 | The table, filters and sortable headers must meet WCAG 2.1 AA, including keyboard operation and an `aria-sort` attribute on the sorted column. | FR-7–FR-10 |
| NFR-4 | Responses and statuses must not be served from a cache older than 30 s. A status change made elsewhere must appear on the next page load. | FR-2 |
| NFR-5 | Student data must be returned only to the owning teacher, and no student name or section value may appear in analytics events. | FR-14, Events |

## Events
| Event name | Fired when | Properties | FR |
|------------|-----------|------------|----|
| `assessment_page_viewed` | Page finishes loading | `assessment_id`: string; `response_count`: int; `status_counts`: {status: int}; `section_label`: "Class"\|"Section"\|"Hour" | FR-1, FR-3 |
| `assessment_filter_applied` | A filter value changes | `assessment_id`; `filter_type`: "section"\|"status"; `filter_value`: string (status name or "section_selected"); `result_count`: int | FR-7, FR-8 |
| `assessment_filters_cleared` | "Clear filters" is clicked | `assessment_id` | FR-9 |
| `assessment_list_sorted` | A column header is clicked | `assessment_id`; `column`: "name"\|"section"\|"status"; `direction`: "asc"\|"desc" | FR-10 |
| `handout_link_clicked` | A quick link is clicked | `assessment_id`; `link_type`: "response"\|"edit" | FR-13 |

## Unit tests
| ID | Verifies | Given | When | Then |
|----|----------|-------|------|------|
| UT-1 | FR-1, FR-2 | Assessment A with 3 responses (Ana/P1/In Progress, Ben/P2/Shared, Cy/P1/Handed In) | Page renders | 3 rows, each with exactly Name, section and Status cells, matching the input |
| UT-2 | FR-3 | Label setting = "Hour" | Page renders | Column header and filter label both read "Hour" |
| UT-3 | FR-3 (edge) | No label setting saved | Page renders | Header and filter label read "Section" |
| UT-4 | FR-4 (edge) | One response with stored status "Graded", plus UT-1 data | Page renders | 3 rows render (none shows "Graded"); one error is logged with that response's ID |
| UT-5 | FR-5 | Student Dee with no stored section | Page renders | Dee's section cell reads "Unassigned"; the section filter includes "Unassigned" |
| UT-6 | FR-6 | Assessment with 0 responses | Page renders | "No responses yet." shows and no table is rendered |
| UT-7 | FR-7 | UT-1 data | Open the section filter, then choose "P1" | Options are All, P1, P2; rows are exactly Ana and Cy |
| UT-8 | FR-8 | UT-1 data | Status filter = "Shared" | Options are in workflow order; only Ben shows |
| UT-9 | FR-9 | UT-1 data | Section = P2 and Status = Handed In | "No students match these filters." shows; clicking "Clear filters" sets both to All and shows 3 rows |
| UT-10 | FR-10 | Names "bob", "Al", "Cy" | Load the page, then click Name twice | Initial order Al, bob, Cy; after 2 clicks Cy, bob, Al |
| UT-11 | FR-11 | One row of each status | Sort Status ascending | Order is Handed In, Ready for Review, In Progress, Shared |
| UT-12 | FR-12 | UT-1 data, Section = P1 | Sort Status descending | Rows are Ana (In Progress), then Cy (Handed In); section filter is still P1 |
| UT-13 | FR-13 | Form with `responderUri` = R and `formId` = F | Panel renders | Response link `href` = R, Edit link `href` = `…/forms/d/F/edit`, both with `target="_blank"` and `rel="noopener"` |
| UT-14 | FR-14 | Teacher T2 who doesn't own assessment A, or a student user | GET `/assessments/A` | Status 403; response body contains no student names |
| UT-15 | NFR-4 | Ben's stored status changes from Ready for Review to In Progress | Page data is requested 31 s later | Ben's row reads "In Progress" |
| UT-16 | NFR-2 | 200 generated rows | Apply a filter, then a sort | Each update finishes in < 200 ms (perf test in CI) |
| UT-17 | NFR-3 | Rendered page | Run axe-core | 0 WCAG 2.1 AA violations; sorted header has `aria-sort` set |
| UT-18 | Events, NFR-5 | UT-1 data | Section = P1, Status = Shared, sort Section asc, click Edit form | Exactly 4 events fire with the expected properties; no payload contains "Ana", "Ben", "Cy" or "P1" |

## Out of scope
- Ingesting Google Form responses, and mapping students to sections (backend).
- Generating AI feedback, the feedback review UI, and export (these are what change the status).
- The section-label setting (admin feature). This page only reads it.
- Opening a single student's response or changing a status from this page.
- Live updates without reload, multi-select filters, search, pagination, and export of the list.

## Assumptions & open questions
- **Dependencies:** the page reads 4 things that other teams or features own: stored responses with student and section, statuses, the label setting, and the form's IDs. If any of these isn't in the database when this is built, the page is blocked.
- **Section source:** teachers provide section information, and the backend maps each student name to a section when the first assessment containing that name is ingested. I've assumed that mapping is stored per student and reused for later assessments.
- **Same name, two students:** if two students in different sections share a name, does the backend's name-based mapping tell them apart? Is there a student ID?
- **Ownership:** I've assumed only the teacher who owns the assessment can see the page. Do co-teachers need access?
- **Filters:** I've assumed each filter takes one value. Multi-select is out of scope.
- **Not automated:** NFR-1 (end-to-end load time) needs a production-like environment. Check it with performance monitoring.
