# Sprint 1 Lab 1: Sprint Planning and Documentation

This sprint introduces the foundational components of the TaskTracker project. You will work individually to scaffold the application, implement basic endpoints, and apply testing principles using `pytest` and GitHub Actions CI.

---

## 🔎 Lab Focus

In this lab, you will set up the foundation for your project and practice good planning habits. You’ll use GitHub for version control, create initial project documentation, and prepare your development environment. This lab focuses on establishing workflow consistency and ensuring that everyone can successfully collaborate using Git and GitHub.

---

## 🎯 Lab Objectives

1. **Set Up the Development Environment**

   * Clone your GitHub Classroom repository and configure a Python virtual environment.
   * Install and manage project dependencies (`Flask`, `pytest`, `pytest-cov`).
   * Understand and navigate the starter project structure.

2. **Apply GitHub Flow for Agile Work**

   * Use issues, project boards, and Agile documentation templates to plan sprint tasks.
   * Create and work with feature branches, pull requests, and merges.

3. **Implement and Validate Early User Stories**

   * Complete `US000` (Initial Setup & Validation) with sanity tests and Flask app factory checks.
   * Implement `US001` (Health Check Endpoint) using TDD to build and validate a simple `/api/health` route.

4. **Practice Test-Driven Development (TDD)**

   * Write simple automated tests to validate environment setup and basic Flask behavior.
   * Move through the RED → GREEN cycle by first writing failing tests and then implementing minimal code to pass.

5. **Configure Continuous Integration (CI)**

   * Set up a GitHub Actions workflow to automatically run the test suite on each commit/PR.
   * Interpret CI results and confirm that all tests pass before merging.

6. **Perform Manual and Automated Validation**

   * Run the Flask application locally to confirm expected behavior.
   * Capture evidence of test execution (screenshots) for documentation and reporting.

---
## **Before You Start...**

Make sure you’re ready to hit the ground running! Before starting this lab, you should:

* ✅ Know how to **use GitHub Issues and Projects** to keep track of your sprint work.
* ✅ Be comfortable using **GitHub Flow**, including:

  * Creating branches
  * Making and committing changes
  * Opening a pull request (PR)
  * Merging your work after review

Also, don’t skip these two important prep steps:

* 📚 **Catch up on previous and current lectures** 
* 📄 **Read All the Material** found on **Blackboard** under the respective `Lab/Project`**. 
* 📄 **Review the Agile Documentation Templates**. This template can be found on **Blackboard** your under the respective Labs for that week.

---

## 📚 Table of Contents

* Phase 1 - Setup Project Environment and Development Workflow
   * P1-1: Clone Your Individual Project GitHub Classroom Repository
   * P1-2: Create and Activate a Virtual Environment, Install Dependencies (IDE)
   * P1-3: Project Directory Structure and Architecture
   * P1-4: Git Workflow B: 🌲 Branch: `s1-setup`

* Phase 2 - Planning and Setup
  * P1-1: Update Agile Documentation
  * P1-2: 📒 Set Up Issue Tracking
  * P1-3: Setup the Sprint 1 Kanban Board
  * P1-4: Git Workflow B: 🌲 Branch: `s1-documentation`

* Phase 3 - Implement User Story `US000`
  * P3-1: US000 Initial Setup & Validation 
  * P3-2: Create a Test for TC-US000-001 
  * P3-3: Create a Test for TC-US000-002 and TC-US000-003 
  * P3-4: Implement the Minimal Code to Pass 
  * P3-5: Git Workflow B: 🌲 Branch: `implement-us000`
  * P3-6: Manually Test TC-US000-004

* Phase 4 - Continuous Integration (CI) with GitHub Actions
  * P4-1: Configure CI
  * P4-2: Git Workflow C: 🌲 Branch: `ci-actions`

* Phase 5 - Implment User Story `US001` Health Check Endpoint
  * P5-1: Create a Test for TC-US001-001 (TDD Red)
  * P5-2: Implement the Health Check Endpoint
  * P5-3: Register the health endpoint whe app is created
  * P5-4: Git Workflow C: 🌲 Branch: `health-check-api`

---

## Phase 1 - Setup Project Environment and Development Workflow

### P1-1: Clone Your Individual Project GitHub Classroom Repository

1. **Accept** the assignment link (TBD) to create your `Individual Project` GitHub repository.
2. **Clone** your new repository to your local system.
3.  **Open** your Repository in your IDE
[!NOTE] You are welcome to use your IDE of choice but all instructions concerning IDE's will be with **VS Code**.

### P1-2: Activate a Virtual Environment and Install Dependencies 
1. 🌱 Create working branch `s1-setup`
2. Set up an isolated Python virtuial environment for the project and install required packages:
 
     ```bash 
    pip install flask pytest pytest-cov     # Install Flask, pytest and pytest-cov in the venv
    pip freeze > requirements.txt           # Creates a requirements.txt document
     ```
   >[!NOTE] 📝 Tutorials for Additional Guidance if Needed:
   >  - **Virtual Environments and Dependencies** (Tutorial `working_with_virtual_environment_dependencies.md`)

### P1-2: Project Directory Structure and Architecture

   1. Your GitHub Classroom Repo should already have structure already implmented. Review it so you understand the starting structure.
   2. As we do the labs you will be given instructions on where to put code and other documents. If it does not exist you will have to create it. The designation will be similar to:
      * 📁 NEW `app/services/time_service.py` if new file.
      * 📁 `app/__init__.py`. Notice NEW is not here.  Further instructions may be given: i.e. append, replace, add, edit or delete. 
   3. Initial Starting Structure

   ```plaintext
   TASKTRACKER/
   ├── .github/
   │   ├── ISSUE_TEMPLATE/                      # Provided with GitHub Classroom repo
   │   └── workflows/
   │       └── python-app.yml                   # GitHub Actions workflow for CI
   ├── app/
   │   ├── __init__.py                          # App factory and setup
   │   └── main.py                            # Application entry point                
   │   
   ├── tests/
   │   ├── __init__.py                          # Marks this directory as a Python package
   │   ├── test_basics.py                       # Basic smoke tests or early setup tests
   │   ├── test_app_factory.py                  # Tests related to app creation and config
   │   ├── test_health.py                       # Tests for the /api/health endpoint
   │   └── test_tasks.py                        # Pytest test file for task-related logic
   ├── docs/
   │   ├── tt_user_stories.md                   # All user stories for the project
   │   ├── s1-agile/                            # Holds All Agile Documents for 
   │   |     ├── s1-planning-docs                  # Holds Planning Documents
   │   |     ├── s1-design-docs/                   # Holds Design Documents
   │   |     └── s1-test-docs/                     # Holds Test Document
   ├── images/
   |   ├── examples                             
   │   └── s1/                                   # Diagrams or visuals per sprint                 
   ```
[!NOTE] 📝 You will add to these as we progress

### P1-3: 🔥 **Complete Git Workflow B:** Feature Branch → PR → Merge → Sync (Standard Workflow)
  * 🚑 See *`git_workflow_guide.md'* for more direction
  * 🌲 Branch: `s1-setup`

>[!NOTE] 💡 Committing in Stages

> You can make multiple **commits** on a branch as you complete different parts of your work—even before pushing to GitHub. Each commit should represent a meaningful change (e.g., "set up project structure", "add form validation", "write tests for endpoint").
>
> This helps organize your progress and makes it easier to troubleshoot or revert individual changes later. Once your work is fully complete and tested, you can **push all commits together** and create your PR.

## Phase 2 Planning and Setup

Recommended templates for your Agile documentation has been provided. This includes sample wording and structure to help you get started. You may use the suggested content as-is or enhance/add to what is there for your clarification needs. These can be found in Blackboard under respective Sprint as a `templates.zip`

### P2-1: Update Agile Documentation

1. 🌱 Create working branch `s1-documentation`
2. 📁 Update or Create the following files:

  * Sprint Plan 
  * Sprint Architecuture 
  * Sprint Test Plan 
  * Sprint Test Cases 
  * Sprint API Reference
  * Any Other documentation that is in `templates.zip` file

### P2-2 📌 Setup Issue Tracking
  
1. 📘 Review the **ISSUE Guidance**  found in the `templates.zip` file
2. ✅ Create:

  * 🖮 **Epic Parent Issues**
  * 🔹 **Sub-Issues** (implementation and testing tasks)
  * ⚪ **Atomic Tasks** for development, documentation, and testing (Optional)

### P2-3 Setup the Kanban Board

1. **Set Up the Kanban Board**

  * Create a **Sprint 1 Project Board** in GitHub.
  * Use the following columns:

    * `Backlog` → `Ready` → `In Progress` → `In Review` → `Done`
  * These represent the typical Agile flow from planned to completed work.

2. **Populate with Issues**

  * Add all sprint-related issues to the board.
  * Issues should begin in the **Backlog** column.
  * As work progresses, move each issue forward through the workflow:

    * `Backlog`: Not yet prioritized
    * `Ready`: Selected for sprint and ready to start
    * `In Progress`: Currently being worked on
    * `In Review`: Work is completed and undergoing review or testing
    * `Done`: Task is complete and merged/deployed

> ✅ Tip: Link the project board to your repository so you can easily track progress within pull requests and issues.

   **Example (yours will differ but should be similar structure):**

   ![example parent issues kanban table](/images/examples/kanban_issues_table.png)

📘 See `how_issues_work.md` for more details

> \[!NOTE] When all sub-tasks for a parent issue are completed and the PR is merged, the parent issue (user story) should automatically close by using `Closes #ISSUE_NUMBER` in your PR description.

### P2-4 🔥 **Complete Git Workflow B:** Feature Branch → PR → Merge → Sync (Standard Workflow)
  * 🚑 See *`git_workflow-guide.md'* for more direction
  * 🌲 Branch: `s1-documentation`

## Phase 3 - Implement User Stories `US000`

We will use Test Driven Development (TDD) to implement User Stories `US000` and `US001`.  Although they are not directly pertinent to the Task Tracker project it does check to see if your `dev environment` is set up correctly and help you to become familiar with APIs.

### P3-1:  Initial Setup & Validation 
Here we will check to make sure our development environments is ready to go for future labs and sprints. 

1. Open Your Individual Project GitHub Classroom Repository 
2. Make sure your local repository `main` has been **updated** and reflects the `PR's` and `Merges` you did earlier.
3. Ensure you are still in your `virtual environment` and the dependencies `flask`, `pytest` and `pytest-cov` are installed.
4. 🌱 Create working branch `implement-us000`

### P3-2: TC-US000-001 (Run a Sanity Check with Pytest)

For this we will need to write an automated test. We’ll start with a very simple test to make sure Pytest is set up correctly and can run tests.

1. 📁 Add `tests/test_basics.py`

   ```python
   # test_basics.py
   def test_addition():
       """
       This test verifies that the testing environment is set up correctly.

       It ensures that:
       - Pytest is installed and can discover and run tests
       - A basic mathematical operation works as expected
       - The test suite reports a passing result for this trivial case

       Note:
       This is a standalone test and does not depend on any application code.
       It serves as an initial check to build confidence in the testing workflow.
       """
       assert 2 + 2 == 4
   ```

2. **Run Pytest** in the terminal (from the project root directory). This test only sees if `pytest` is working.

   ```bash
   pytest -v
   ```
   You should see Pytest collect the tests and report that 1 test passed (assuming no other tests have been written yet). This confirms your environment and Pytest configuration are working correctly. Example:

   ![example pass sanity](/images/examples/example_sanity.png)

3. 📸 Take a Screenshot: `images/s1/sanity_test.png` of the terminal showing the test result and save the screenshot to the `images/s1/` folder in your repo.

  * Complete **Workflow D: Feature Branch → Multiple Commits → Then Merge via Workflow B or C when directed to do so** 
  * **Do not** Merge yet until directed.
  * 🚑 See *`git_workflow-guide.md'* for more direction
  * Branch: `implement-us000`
  *Example, **Title:** *TC-US000-001 (Sanity Check)* **Description:** *This test verifies that the testing environment is set up correctly. `tests/test_basics.py`)* 
  * ⚠️ If tests are not successful and you are unable to resolve see `common_instructions.md`
   
#### P3-3: Create a Test for TC-US000-002 and TC-US000-003

We will check to make sure the Flask application can be created properly and behaves as expected before any routes are added:

1. 🌿 Continue Using `implement-us000`
2. **Write the test first (TDD – Red Phase):**

   * Open the file `tests/test_app_factory.py`. If it’s empty, add the following test functions to it:

     ```python
     # tests/test_app_factory.py
     from app import create_app
     from flask import Flask

     def test_create_app_returns_flask_instance():
         """
         tc-us000-002: The create_app function should return a Flask app instance.
         """
         app = create_app()
         assert isinstance(app, Flask)

     def test_app_returns_404_when_no_routes_defined():
         """
         tc-us000-003: When no routes are defined, the Flask app should return 404 for the index.
         """
         app = create_app()
         client = app.test_client()
         response = client.get('/')
         assert response.status_code == 404
     ```

     > [!NOTE]
     > These tests correspond to acceptance criteria for US000. They verify that our app factory works (returns a Flask app) and that when the app has no routes defined, a request to the base URL returns a 404 by default.

3. Run Pytest to execute the tests:

     ```bash
     pytest -v
     ```

     > [!NOTE]
     > Pytest should now find 3 tests in the `tasktracker/tests` folder: the addition test from earlier, and the two new tests in `test_app_factory.py`. At this point, not all 3 will pass – the Flask tests will fail because we haven’t implemented `create_app()` yet.

4. 📸 Take a Screenshot: `images/s1/failed_flask_app_tests.png`.  The failure should be something like:
   
   ```bash

   `____________________ ERROR collecting tests/test_app_factory.py _____________________ 
   ImportError while importing test module 'E:\repo\tasktracker_check_s1_1\tests\test_app_factory.py'.
   C:\Users\talon\AppData\Local\Programs\Python\Python313\Lib\importlib\__init__.py:88: in import_module
      return _bootstrap._gcd_import(name[level:], package, level)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
   tests\test_app_factory.py:2: in <module>
      from app import create_app
   E   ImportError: cannot import name 'create_app' from 'app' (E:\repo\tasktracker_check_s1_1\app\__init__.py)`
   ```   
### P3-4: Implement the minimal code to pass the tests (TDD – Green Phase)

1. 🌿 Continue Using `implement-us000` ️
2. 📁 `app/__init__.py`  ️️ ️⚠️ Look in `app/__init__.py` **NOT** `tests/__init__.py`
  
   ```python
   # app/__init__.py
   from flask import Flask
  
   def create_app():
      """
      Creates a Flask application with the health route registered.

      Returns:
         A configured Flask app
      """

      app = Flask(__name__)
      return app
   ```

  👉  This code creates a Flask app. We haven’t defined any routes yet (we will add the `api/health` route soon), so by default the app will return a 404 for any request, which is the expected behavior for our tests at this stage.

3. Run all tests (Pytest) to confirm all 3 tests now pass (🟢 GREEN stage)

  ```bash
  pytest -v
  ```
4. 📸 Take a Screenshot: `images/s1/pass_flask_app_tests.png` 

### P3-5: Git Workflow B: Feature Branch → PR → Merge → Sync (Standard Workflow)
  * 🚑 See *`git_workflow-guide.md'* for more direction
  * 🌲 Branch: `implement-us000`
  * ⚠️ If tests are not successful and you are unable to resolve see `common_instructions.md`

#### P3-6 Manually Test TC-US000-004 (Verify Flask Application Runs)

1. Activate the virtual environment.
2. Run `flask run` in the terminal.
3. Navigate to `http://127.0.0.1:5000/`.
4. **Expected Result:** The application starts without crashing; 404 or default response is shown. 
5. 📸 Take a Screenshot: `images/s1/flask_run.png` 

  ![example TC-US000-004 Pass](/images/examples/tc_000_004_pass.png)

##  Phase 4 - Continuous Integration (CI) with GitHub Actions

This CI workflow will be triggered on pushes and pull requests to the `main` branch, and it will install your project’s dependencies and run your Pytest test suite automatically.

### P4-1: Configure Continuous Integration (CI) with GitHub Actions

1. 🌱 Create working branch `ci-actions`
2. 📁 `.github/workflows/python-app.yml`.  

  ```yml
  # 👷‍♀️ GitHub Actions Workflow for Python Testing and Code Coverage

  # 🟡 This workflow will run automatically:
  # - when code is pushed to the "main" branch
  # - when a pull request is opened against the "main" branch
  # - unless the change is only to ignored files like markdown, docs, or README

  name: Python application
  
  on:
    push:
      branches: [ "main" ]
      paths-ignore:
        - '**.md'           # Skip running CI if only markdown files change
        - 'docs/**'         # Skip if only docs are updated
        - '**.rst'          # Skip reStructuredText files
        - 'LICENSE'         # Skip license updates
        - '.gitignore'      # Skip gitignore-only changes
        - 'README*'         # Skip README edits
    pull_request:
      branches: [ "main" ]
      paths-ignore:
        - '**.md'
        - 'docs/**'
        - '**.rst'
        - 'LICENSE'
        - '.gitignore'
        - 'README*'
  
  jobs:
    build:  # 🔨 Job name
      runs-on: ubuntu-latest  # 🖥️ This job will run in a virtual machine with Ubuntu
  
      steps:
        # Step 1: Get your code
        - name: Checkout Repository
          uses: actions/checkout@v4
        # 📂 This downloads your repository's files into the CI environment
  
        # Step 2: Set up Python
        - name: Set up Python
          uses: actions/setup-python@v5
          with:
            python-version: "3.13.5"  # Python version must match your local dev environment
  
        # Step 3: Install dependencies
        - name: Install dependencies
          run: |
            python -m pip install --upgrade pip  # Upgrade pip
            pip install -r requirements.txt      # Install all Python packages listed in requirements.txt
  
        # Step 4: Run tests with coverage tracking
        - name: Run tests with coverage
          run: |
            pytest --cov=app --cov-report=term-missing
            #  This runs pytest and measures how much of the 'app' folder is tested
            # --cov=app → tracks coverage in the 'app' directory
            # --cov-report=term-missing → shows which lines were not tested
  
        # (Optional) Step 5: Enforce a minimum test coverage percentage
        # - name: Enforce minimum coverage
        #   run: |
        #     coverage report --fail-under=80
        #     # ❌ This will fail the build if total coverage is below 80%
  
        # (Optional) Step 6: Save the HTML version of the coverage report as an artifact
        # - name: Upload coverage HTML report
        #   uses: actions/upload-artifact@v3
        #   with:
        #     name: coverage-html
        #     path: htmlcov/
        #     # 📁 This allows you to download and view the full HTML coverage report after CI runs
  ```

 > [!NOTE] Continuous Integration (CI) is used in real-world projects to automatically build and test code with each change, helping to catch bugs and issues early. In the context of GitHub Flow (commit → push → PR), every time you push code or open a pull request, the CI pipeline runs your test suite on GitHub. A successful run (indicated by a check mark on your PR) gives confidence that your code meets the project’s requirements before you merge it.

### P4-2: **Complete Git Workflow C:** Feature Branch → PR → CI → Merge → Sync (CI Workflow)
* 🚑 See *`git_workflow-guide.md'* for more direction
* 🌲 Branch: `ci-actions`
* ❌ Wait for CI completion and pass before merging
* ⚠️ If tests are not successful and you are unable to resolve see `common_instructions.md`
   
---

## Phase 5 - US001: Health Check Endpoint

### P5-1 TC-US001-001 Using TDD (Create Health Endpoint (API))

1. 🌱 Create working branch `health-check-api`
2.  📁 `tests/test_health.py`
  ```python
  # tests/test_health.py
  from app import create_app

  def test_health_check():
    """
    tc-us001-001: The /api/health endpoint should return a 200 OK with {"status": "ok"}.
    """
    app = create_app()
    client = app.test_client()
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}
   ```
   - This test is based on the acceptance criteria for US001 – it expects that hitting the `/api/health` route yields a 200 response and a JSON payload `{"status": "ok"}`.

3. Run all tests to confirm some now fail (🔴 RED stage).

   ```bash
   pytest -v
   ```
4. 📸 Take a Screenshot: `images/s1/health_test_fail.png`
   
   > [!NOTE]
   > This time, you should see the new test run and **fail**, since we haven’t implemented the `/api/health` route yet. Pytest will report something like *1 failed, 3 passed* (the three earlier tests pass, and the new one fails). This is the **red** phase of TDD – our test has identified a missing feature. Example:

   ![example failed health](/images/examples/failed_health.png)

5. Inspect the failure output to confirm that it fails for the expected reason (likely a 404 Not Found, because the route doesn’t exist yet). This ensures our test is valid and testing what we intend.

> 💡 *It’s okay (and expected) that the test fails at this point.* We are driving development with a test that defines the desired behavior. In the next step, we will write the minimum code needed to make this test pass.

### P5-2 Implement the Health Check Endpoint (US001)

  Now that we have a failing test demanding a `/api/health` endpoint, implement the functionality to make the test pass. For now, we will keep the implementation simple and focused on making the test pass. (We will refactor for scalability, maintainability, and ease of testing later.)

1. 🌿 Continue working branch `health-check-api`
2. 📁 `app/health.py`  and define the `/api/health` route in it:

  ```python
  # app/health.py
  from flask import jsonify

  def register_health_route(app):
    """
    Registers a route that returns a simple health check response.

    The route is registered at ``/api/health`` and returns a JSON response with a status of "ok" and a HTTP status of 200.

    :param app: The Flask application to which the route should be registered.
    :type app: ~flask.Flask
    """
    @app.route("/api/health")
    def health():
        return jsonify(status="ok"), 200
  ```
  This defines a route `/api/health` that returns the desired JSON and status code. We use a helper function `register_health_route(app)` to attach the route to our Flask app.

### P5-3: Register the New Health Route

1. 🌿 Continue working branch `health-check-api`
2. 📁 `app/__init__.py`  

  ```python
  # app/__init__.py
  from flask import Flask
  from app.health import register_health_route

  def create_app():
    """
    Creates a Flask application with the health route registered.

    Returns:
        A configured Flask app
    """
    
    app = Flask(__name__)
    register_health_route(app)
    return app
  ```

3. Run all tests to confirm they now pass (🟢 GREEN stage). 📸 Take a Screenshot: `images/s1/health_test_pass.png` 

```bash
pytest -v
```

  Now the `test_health_check` should pass along with all previous tests. You should see **4 passed** indicating that all tests are successful. If the health test still fails, debug your implementation – ensure the route is correctly registered and returns exactly the JSON the test expects.

  ![example pass health](/images/examples/health_test_success.png)

#### P5-4:  Workflow C: Feature Branch → PR → CI → Merge → Sync (CI Workflow)
  * 🚑 See *`git_workflow-guide.md'* for more direction
  * Branch: `health-check-api`
  * ❌ Wait for CI completion and pass before merging
  * ⚠️ If tests are not successful and you are unable to resolve see `common_instructions.md`
  
---

## ✅ Submission Checklist to GitHub Repository

Before concluding, ensure you have the following deliverables have been implemented in the Repository via required Pull Requests/Branches:

* [ ] Setup Project Environment and Development Workflow
* [ ] Updated Agile Documentation
* [ ] Set Up Issue Tracking
* [ ] Setup the Sprint 1 Kanban Board
* [ ] Implement User Story `US000`
* [ ] Configure CI
* [ ] Implment User Story `US001` Health Check Endpoint
* [ ] All Tests Pass in CI
    * [ ] Unit Tests
* [ ] Screenshots 
    * [ ] `images/s1/sanity_test.png`
    * [ ] `images/s1/failed_flask_app_tests.png`
    * [ ] `images/s1/pass_flask_app_tests.png`
    * [ ] `images/s1/flask_run.png`
    * [ ] `images/s1/health_test_fail.png`
    * [ ] `images/s1/health_test_pass.png`

## GitHub Flow followed (feature branches, PRs, CI for each).
  
  * [ ] `s1-documentation`
  * [ ] `implement-us000`
  * [ ] `health-check-api`

---


