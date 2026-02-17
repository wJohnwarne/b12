# B12 Application — Plan and Questions to Answer

This document has two parts: **Technical plan** (what to build) and **Questions to answer** (what you must provide for the form — no suggested answers here).

---

## Part 1: Technical plan

### 1. Python script (submit to B12)

- **Location:** e.g. `temp-b12-application/submit_application.py` (or a script in repo root if you prefer).
- **Behaviour:**
  1. Build payload with: `timestamp` (ISO 8601, current time at run), `name`, `email`, `resume_link`, `repository_link`, `action_run_link`.
  2. Serialize JSON: keys **sorted alphabetically**, **no extra whitespace**, UTF-8. (Use same serialization for both signing and request body.)
  3. Compute HMAC-SHA256 of raw UTF-8 body with key `hello-there-from-b12`; format as `sha256={hex-digest}`.
  4. POST to `https://b12.io/apply/submission` with:
     - Body: that JSON (Content-Type application/json, UTF-8).
     - Header: `X-Signature-256: sha256={hex-digest}`.
  5. On HTTP 200: parse response, print the `receipt` value so it appears in the CI log.
  6. On non-200 or parse error: exit non-zero and print error (so CI fails visibly).

- **Inputs:** Script must get `name`, `email`, `resume_link`, `repository_link`, and `action_run_link` from environment variables (or args) so the **GitHub Action** can inject:
  - Repo URL
  - Run URL (e.g. from `GITHUB_SERVER_URL`, `GITHUB_REPOSITORY`, `GITHUB_RUN_ID`).

### 2. GitHub Action (or other CI)

- **Workflow:** On a suitable trigger (e.g. `workflow_dispatch` or push to a branch), run the Python script.
- **Secrets/env:** Pass into the script: applicant name, email, resume link, repo link, and the **current run URL** (so the run that does the POST is the one linked).
- **Run URL format (GitHub):**  
  `https://github.com/<owner>/<repo>/actions/runs/<run_id>`  
  Use `${{ github.server_url }}/${{ github.repository }}/actions/runs/${{ github.run_id }}`.
- **Output:** Ensure the script’s printed receipt is visible in the Actions log so you can copy it into the form.

### 3. Verification

- Run the Action; confirm POST returns 200 and receipt is printed.
- Optionally verify signature locally (e.g. re-run HMAC on the same canonical JSON and compare to example digest from the job posting).

### 4. Resume link for the script

- The **script**’s `resume_link` must be a **URL** (e.g. hosted PDF or LinkedIn). If the repo has a CV in `public/cv/...`, you’ll need a public URL (e.g. from GitHub raw, or from this site’s deployed URL if applicable).

---

## Part 2: Questions to answer (form fields)

These are the items that **you** must decide and fill in. No answers are suggested — only what’s needed.

### Required fields

1. **First Name** — What to put in “First Name”.
2. **Last Name** — What to put in “Last Name”.
3. **Email** — (Form prefills `wjohnwarne@gmail.com`; confirm or change.)
4. **Country** — Which country to select.
5. **Phone** — Whether to provide a number and what it is.
6. **Location (City)** — Which city (or “Locate me”).
7. **Resume/CV** — Which file to attach (or manual entry); must be one of pdf, doc, docx, txt, rtf.
8. **Submission receipt/token** — From the CI run after the technical exercise succeeds (copy from log).
9. **LinkedIn Profile** — Full URL to your LinkedIn profile.
10. **Github** — Full URL to your GitHub profile (or “other forge” if not GitHub).
11. **Website or Portfolio Link** — URL to a single primary site/portfolio.
12. **What stack are you most experienced with?** — Short description with years of full-time experience per technology (e.g. Python: X years; React: Y years; etc.).
13. **What are your salary expectations for this position?** — Number/range or statement.

### Optional / conditional

14. **Cover Letter** — Whether to attach or paste text, and what to say.
15. **Education** — For each entry: School (name), Degree (type). Add more if needed.
16. **How did you hear about this job?** — One-line answer (e.g. job board, referral, company site).

### Consistency with technical submission

- The **name** and **email** in the Python payload should match the form’s First Name + Last Name and Email.
- The **resume_link** in the payload should point to the same resume (or same person) as the attached Resume/CV.
- The **repository_link** will be this repo (or the one you use for the exercise).
- The **action_run_link** will be the specific CI run that successfully submitted (so they can see the run).

---

## Checklist (concise)

**Technical**
- [ ] Implement Python script (canonical JSON, HMAC-SHA256, POST, print receipt).
- [ ] Add GitHub Action that runs script and passes repo URL, run URL, name, email, resume_link.
- [ ] Ensure resume is available at a public URL for `resume_link`.
- [ ] Run Action, get 200, copy receipt from log.

**Form**
- [ ] First Name, Last Name, Email, Country, Phone, Location (City).
- [ ] Resume/CV attached or entered.
- [ ] Submission receipt pasted (from CI).
- [ ] LinkedIn, Github, Website/Portfolio URLs.
- [ ] How did you hear about this job?
- [ ] Stack + years of experience.
- [ ] Salary expectations.
- [ ] Cover letter (optional).
- [ ] Education (School, Degree per entry).

Once the technical part is done and the receipt is in hand, fill the form and submit.
