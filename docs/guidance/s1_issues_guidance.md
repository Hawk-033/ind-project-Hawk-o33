# Sprint 1 Issue Guidance

## Use ISSUE_TEMPLATE `Sprint Epic` Parent Epic: Sprint 1 Completion 

- *Title:* **Sprint 1 Acceptance Criteria** 
- *Description:* 
   
    This Sprint includes foundational work on the TaskTracker project including environment setup, testing pipelines, initial API endpoints, and a CLI stub interface. Completion of Sprint 1 requires all the following criteria to be met.

    - **Sprint-Level Completion Criteria** (Product Owner Level) (see `s1_sprint_plan`)
    
    
    - **Definition of Done**  (applies to each user story or task) (see `s1_sprint_plan`)

    ---

  - 📂 Sub-Issues from EPIC
    
    -  Break out each of the above to be their own issue (sub-issue of EPIC)
    
**Example Sub-Issue:** 
* Sub_Issue #1 
  * [ ] All selected user stories (US000–US004) are completed and marked “Done”
    *Use the `tt_user_stories`* Acceptance Criteria
    * **US001 – Health Check Endpoint**:
        * [ ] `GET /api/health` returns `{ "status": "OK" }`
        * [ ] Response includes HTTP 200 status code
        * [ ] Endpoint has automated test using `pytest`
        * [ ] CI is configured to run the test on every push to `main` 
    * **US002 – Add Task via API**: 
        * [ ] `POST /api/tasks` accepts a JSON body with a task title
        * [ ] Task is added to an in-memory list or temporary storage
        * [ ] Title field is required; request fails with a 400 error if missing or empty
        * [ ] Valid requests return 201 and include the new task in JSON
        * [ ] All logic is covered by unit tests
    * **US003 – View Tasks (List)**: 
        * [ ] `GET /api/tasks` returns a JSON array of all tasks
        * [ ] Each task includes `id`, `title`, and `completed` status
        * [ ] Endpoint returns 200 with correct structure even when task list is empty
        * [ ] Tests validate response structure and content
    * **US004 - Add Task via CLI (stub)**
        * [ ] Prompt for task title and description
        * [ ] Add task to in-memory list (Sprint 1 only)
        * [ ] Display confirmation message 

* Sub_Issue #2
  * [ ] Continuous Integration (CI) via GitHub Actions runs on every push and passes for all merged branches
    - [ ] #CI001 – Configure GitHub Actions for testing workflow
    - [ ] #CI002 – Set up and verify `pytest-cov` integration and include report in CI
    
    
**  **📂 Cosmic Sub-Issues**- 🔧 Sprint-Level Technical Tasks `Optional`. Especially useful in a Group Setting. 

**Example Cosmic - Optional**
   
  - 📄 Documentation
    - [ ] #DOC001 001 – Create and publish initial `README.md` with setup, CLI, and API instructions
    - [ ] #DOC001-002 - Update docs/api_documentation.md with new endpoints
    - [ ] #DOC001-003 - Update README.md with persistence and blueprint structure
    - [ ] #DOC001-004 - Update `docs/test_documentation/s1_test_plan.md`
    - [ ] #DOC001-005 - Add Sprint 1 summary to `docs/test_documentation/s1_test_report.md`
    - [ ] #DOC001-006 – Create `docs/cli_usage.md` or update `README.md` to document CLI usage (US004)
    - [ ] #DOC001-007 - Begin `docs/api_documentation.md` with Sprint 1 endpoints



