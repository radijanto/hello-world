# PRD: Assessment Page — N² Workspace

**TL;DR**
A page in N² Workspace for a unique assessment associated to the teacher workspace. It lists every student whose response has been pulled into N².

**User stories**
As a teacher, I want to see every student who has responded to an assessment and their metadata (section, status), so that I know where each student is without opening Google Forms.

As a teacher, I want quick links to the Google form's response link and editor, so that I can share or change the assessment without searching Google Drive.

**Functional requirement**
- When a teacher opens an assessment page, show the assessment title and the student record list with one row per student who has a stored response to that assessment.
- The table has 3 fields:  Student Name, Section/Hour/Class, and Status. The values must come from the N² database as of page load.
- The Section/Hour/Class column's header and the label of its filter is based on the teacher setting where they select ("Class", "Section" or "Hour"). If no setting is saved, default to "Section". If no data on Section/Hour/Class, leave the value as blank.
- Status must show exactly one of the 4 workflow values. A row whose stored status is anything else must not render, and the page must log an error with the response ID.
- Clicking on a row will bring the user to the specific student page.
- Filter on status and Section/Hour/Class.
- Sorting on all fields.

**Non-functional requirement**
- No student name or section value may appear in analytics events.
- Filter and sort selections persist during the logged in active user session.

**Events**
assessment_page_viewed - page finishes loading
assessment_handoutlink_clicked - A quick link is clicked
