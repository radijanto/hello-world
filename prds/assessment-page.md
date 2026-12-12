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

**Unit tests**
- Given an assessment with responses from Ana (P1, Handed In) and Ben (P2, Shared), when the teacher opens the page, then the title shows and exactly 2 rows show with those Name, Section and Status values.
- Given the teacher setting is "Hour", when the page loads, then the column header and its filter label read "Hour".
- Given no setting is saved, when the page loads, then the header and filter label read "Section".
- Given Cy has no section data, when the page loads, then Cy's section cell is blank.
- Given a response with stored status "Graded", when the page loads, then that row does not render and one error is logged with its response ID.
- Given the list above, when the teacher clicks Ben's row, then the browser goes to Ben's student page.
- Given the list above, when the status filter is set to "Shared", then only Ben shows; when the section filter is set to "P1", then only Ana shows.
- Given students "bob", "Al" and "Cy", when the Name header is clicked, then they sort Al, bob, Cy; when it is clicked again, they sort Cy, bob, Al. Repeat for Section and Status.
- Given status filter "Shared" and a sort by Name descending, when the teacher leaves the page and comes back in the same session, then both are still applied; after logging out and back in, both are reset.
- Given the page loads and a quick link is clicked, then `assessment_page_viewed` and `assessment_handoutlink_clicked` each fire once, and no payload contains "Ana", "Ben", "P1" or "P2".

**Open questions**
- There's no functional requirement for the Handout quick links yet (the 2 links, their URLs, and whether they open in a new tab), though the user story and event cover them.
- Status sort order: workflow order (Handed In → Ready for Review → In Progress → Shared) or alphabetical?
- Students with the same name: can the backend tell them apart, or is there a student ID?
