# B12 Application — Temp Workspace

Encapsulates the B12 Full Stack Engineer (Backend Emphasis) application.

## Data to edit (one place)

**`application-data.json`** — Edit this file only. Set:

- **name** — Your full name (must match the application form).
- **email** — Your email (must match the form).
- **resume_link** — Public URL to your resume (PDF, LinkedIn, or hosted page).  
  The CV in this repo is at `public/cv/william-warne-engineer-cv.pdf`; use a deployed URL or a raw/hosted link if you use that file.

`repository_link` and `action_run_link` are filled automatically when the script runs in GitHub Actions.

## Reviewing the data used

- **Before running:** Open **`application-data.json`** and confirm `name`, `email`, and `resume_link` are correct.
- **After running the Action:** In the workflow run log, the script prints the full payload (all six fields) under *"Data used for this submission"* so you can verify exactly what was sent. The receipt to copy into the form appears under *"Submission receipt"*.

## How to run the technical submission

1. Commit and push your changes (including updated `application-data.json`).
2. In GitHub: **Actions** → **B12 application submit** → **Run workflow**.
3. When the run finishes, open the run and copy the **Submission receipt** from the log into the application form field.

## Files

| File | Purpose |
|------|--------|
| **application-data.json** | **Edit here:** name, email, resume_link. |
| **submit_application.py** | Script: canonical JSON, HMAC-SHA256, POST, print receipt. No edits needed unless you change behaviour. |
| **00-raw-application-information.md** | Raw capture: job description, technical requirements, form fields. |
| **01-plan-and-questions.md** | Plan + list of every form question to answer (no suggested answers). |

Workflow that runs the script: **`.github/workflows/b12-submit.yml`** (trigger: manual **Run workflow**).
