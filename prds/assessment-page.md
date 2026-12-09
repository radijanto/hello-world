# PRD: Assessment Page — N² Workspace

> ⚠️ **Complexity flag: heavy dependencies.** The page itself is small (<1,000 LOC, decomposable), but it relies on 4 data sources: (1) Google Forms API for responses and form links, (2) the class roster mapping students to Class/Section/Hour, (3) the teacher preference for the section label, and (4) the status workflow, which Google Forms doesn't provide. Drop this flag if all four already exist in N². **Suggested split:** PRD A: list of submissions + Quick Links (Google Forms + roster only). PRD B: Status column and filter (once the status workflow is defined). PRD C: section-label preference (if not already built).

## TL;DR
A page in N² Workspace for one assessment, which is backed by one Google Form. It shows the students who have responses, with their Class/Section/Hour and status. Teachers can filter and sort the list, and open the form's response link and editor link in one click. The goal: a teacher sees where each student is on an assessment without leaving N².

## User stories
- **US-1:** As a teacher, I want to see every student who has responded to an assessment, with their section and status, so that I know where each student is without opening Google Forms.
- **US-2:** As a teacher, I want to filter the list by section and by status, so that I can focus on one group of students at a time.
- **US-3:** As a teacher, I want to sort the list by any column, so that I can find students or group them quickly.
- **US-4:** As a teacher, I want quick links to the form's response page and editor, so that I can share or change the assessment without searching Google Drive.

## Functional requirements
| ID | Requirement | Story |
|----|-------------|-------|
| FR-1 | When a teacher opens `/assessments/{id}`, the page must show the assessment title and a table with one row per student who has a response linked to that assessment's Google Form. | US-1 |
| FR-2 | Each row must show exactly 3 columns: Student Name, the section column, and Status. | US-1 |
| FR-3 | The section column's header and the label of its filter must use the teacher's saved preference: "Class", "Section" or "Hour". If no preference is saved, they must show "Section". | US-1 |
| FR-4 | Status must be exactly one of: "Handed In", "Ready for Review", "In Progress", "Shared". | US-1 |
| FR-5 | When no student has a response, the table must be replaced by the message "No responses yet." | US-1 |
| FR-6 | The section filter must list each distinct section value in the assessment's roster, plus "All" (the default). Choosing a value must show only rows with that section. | US-2 |
| FR-7 | The status filter must list "All" (the default) and the 4 statuses. Choosing a status must show only rows with that status. | US-2 |
| FR-8 | When both filters are set, only rows that match both must show. When none match, the table must show "No students match these filters." and a "Clear filters" button that resets both filters to "All". | US-2 |
| FR-9 | Clicking a column header must sort the list by that column in ascending order. Clicking the same header again must switch to descending order. The default sort is Student Name ascending. | US-3 |
| FR-10 | Status must sort in workflow order (In Progress → Handed In → Ready for Review → Shared), not alphabetically. Name and section must sort alphabetically, ignoring case. | US-3 |
| FR-11 | Sorting must apply only to the rows the current filters show, and must not reset either filter. | US-2, US-3 |
| FR-12 | The "Handout quick link" panel must show 2 links, "Response link" (the form's `responderUri`) and "Edit form" (`https://docs.google.com/forms/d/{formId}/edit`). Both must open in a new tab. | US-4 |
| FR-13 | When a user who is not a teacher on the assessment's class opens the page, the system must return 403 and show no student data. | US-1 |

## Non-functional requirements
| ID | Requirement (measurable) | Applies to |
|----|--------------------------|------------|
| NFR-1 | The table must render within 2 s at p95 for an assessment with up to 200 responses. | FR-1 |
| NFR-2 | Filtering and sorting must update the table within 200 ms on the client, for up to 200 rows. | FR-6–FR-11 |
| NFR-3 | The table, filters and sortable headers must meet WCAG 2.1 AA, including keyboard operation and an `aria-sort` attribute on the sorted column. | FR-6–FR-9 |
| NFR-4 | Response data must be no more than 60 s older than Google Forms when the page loads. | FR-1 |
| NFR-5 | Student data must be returned only to authorized teachers, and no student PII may appear in analytics events. | FR-13, Events |

## Events
| Event name | Fired when | Properties | FR |
|------------|-----------|------------|----|
| `assessment_page_viewed` | Page finishes loading | `assessment_id`: string; `response_count`: int; `section_label`: "Class"\|"Section"\|"Hour" | FR-1, FR-3 |
| `assessment_filter_applied` | A filter value changes | `assessment_id`; `filter_type`: "section"\|"status"; `filter_value`: string; `result_count`: int | FR-6, FR-7 |
| `assessment_filters_cleared` | "Clear filters" is clicked | `assessment_id` | FR-8 |
| `assessment_list_sorted` | A column header is clicked | `assessment_id`; `column`: "name"\|"section"\|"status"; `direction`: "asc"\|"desc" | FR-9 |
| `handout_link_clicked` | A quick link is clicked | `assessment_id`; `link_type`: "response"\|"edit" | FR-12 |

## Unit tests
| ID | Verifies | Given | When | Then |
|----|----------|-------|------|------|
| UT-1 | FR-1, FR-2 | Assessment A with 3 responses (Ana/P1/In Progress, Ben/P2/Shared, Cy/P1/Handed In) | Page renders | 3 rows, each with exactly Name, section and Status cells, matching the input |
| UT-2 | FR-3 | Teacher preference = "Hour" | Page renders | Column header and filter label both read "Hour" |
| UT-3 | FR-3 (edge) | No preference saved | Page renders | Header and filter label read "Section" |
| UT-4 | FR-4 (edge) | A response arrives with status "Graded" | Data is mapped | Mapping rejects it and logs an error, and the row is not rendered with "Graded" |
| UT-5 | FR-5 | Assessment with 0 responses | Page renders | "No responses yet." shows and no table is rendered |
| UT-6 | FR-6 | UT-1 data | Section filter = "P1" | Rows are exactly Ana and Cy; filter options are All, P1, P2 |
| UT-7 | FR-7 | UT-1 data | Status filter = "Shared" | Only Ben shows |
| UT-8 | FR-8 | UT-1 data | Section = P2 and Status = Handed In | "No students match these filters." shows; clicking "Clear filters" sets both to All and shows 3 rows |
| UT-9 | FR-9 | Names "bob", "Al", "Cy" | Load the page, then click Name twice | Initial order Al, bob, Cy; after 2 clicks Cy, bob, Al |
| UT-10 | FR-10 | One row of each status | Sort Status ascending | Order is In Progress, Handed In, Ready for Review, Shared |
| UT-11 | FR-11 | UT-1 data, Section = P1 | Sort Status descending | Rows are Cy, then Ana; section filter is still P1 |
| UT-12 | FR-12 | Form with `responderUri` = R and `formId` = F | Panel renders | Response link `href` = R, Edit link `href` = `…/forms/d/F/edit`, both with `target="_blank"` and `rel="noopener"` |
| UT-13 | FR-13 | A student user, or a teacher not on the class | GET `/assessments/{id}` | Status 403; response body contains no student names |
| UT-14 | NFR-2 | 200 generated rows | Apply a filter, then a sort | Each update finishes in < 200 ms (perf test in CI) |
| UT-15 | NFR-3 | Rendered page | Run axe-core | 0 WCAG 2.1 AA violations; sorted header has `aria-sort` set |
| UT-16 | Events | UT-1 data | Status filter = Shared, then sort Section asc, then click Edit form | Exactly 3 events fire with the expected properties; no event payload contains a student name |

## Out of scope
- Opening a single student's response, grading, or changing a student's status from this page.
- Creating or connecting a Google Form to an assessment.
- Multi-select filters, text search, pagination, and export.
- Choosing the section-label preference (this PRD only reads it).

## Assumptions & open questions
- **Status source:** Google Forms has no status field. Where do the 4 statuses come from, and what moves a student from one to the next? (This is a blocking dependency.)
- **"Submitted responses" vs. "In Progress":** a student who is "In Progress" hasn't submitted. Should the list show only students with a response, or the whole roster, so that "In Progress" covers students who haven't started?
- **Matching students:** I've assumed a response is matched to a roster student by Google account email. Responses from unmatched emails aren't shown.
- **"Shared":** what is shared, and with whom (for example, feedback shared back to the student)?
- **Students in several sections:** I've assumed a student appears once, under the section linked to the assessment.
- **Filters:** I've assumed each filter takes one value. Multi-select is out of scope.
- **Not automated:** NFR-1 (end-to-end load time) and NFR-4 (freshness against Google Forms) need a live Google API. Check them with production monitoring, not unit tests.
