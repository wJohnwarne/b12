# B12 Full Stack Engineer (Backend Emphasis) — Raw Application Information

**Role:** Full Stack Engineer (Backend Emphasis)  
**Location:** Anywhere  
**Source:** Captured from job posting and application form.

---

## Job description (summary)

- Software as craft; improving the world as the reason. Engineers: prioritize, conceptualize, co-design, build, test, engage users.
- Generalists, full-stack encouraged; this role emphasizes **backend** skills and interest.
- Value: sharing work (papers, open source Orchestra), mentoring, teaching.

**Tech (current):**
- Python/Django, TypeScript/React
- AWS: S3, EC2, Elastic Beanstalk, Redshift; Docker; PostgreSQL; SQL; AI in product and tooling; high backend test coverage; CI/CD; point-in-time recovery

**Good fit if:**
- 4+ years building products/systems in production (flexible on years)
- Strong communicator; comfortable with time management and priorities
- Passionate about future of work; enjoy learning and teaching
- Some mobile experience
- Backend + frontend comfort, deeper background/interest on backend
- Care about mission of helping people do meaningful work

**Apply even if:** You don’t match every item; they favor talent and interest. Encouraged if woman, person of color, underrepresented minority, or LGBTQIA+.

---

## How to apply (instructions from posting)

1. **Pointer to CV/resume/LinkedIn/career summary** — required.
2. **Optional:** GitHub or other OSS profile.
3. **Technical challenge:** Implement and run via CI (see Technical requirements below).
4. **Privacy:** Application may be visible via public GitHub; can obfuscate “B12” etc.; can contact them for alternative process.
5. **AI use:** AI assistance on the exercise is allowed.

---

## Technical requirements (exact)

- **Create a Python script** run by a **GitHub Action** (or other Git forge CI).
- **POST** to: `https://b12.io/apply/submission`
- **Body:** JSON, all fields required:
  - `timestamp` — ISO 8601 (e.g. `2026-01-06T16:59:37.571Z`)
  - `name` — Your name
  - `email` — Your email
  - `resume_link` — URL to PDF/HTML/LinkedIn (or similar)
  - `repository_link` — URL to GitHub (or other forge) repo
  - `action_run_link` — URL to the CI run that performed the POST (e.g. `https://github.com/user/repo/actions/runs/<run_id>`)

- **JSON format:**
  - No extra whitespace (compact).
  - Keys **sorted alphabetically**.
  - UTF-8 encoded.
  - Example canonical form:
    `{"action_run_link":"...","email":"...","name":"...","repository_link":"...","resume_link":"...","timestamp":"..."}`

- **Header:** `X-Signature-256: sha256={hex-digest}`
  - `hex-digest` = HMAC-SHA256 of the **raw UTF-8 JSON body**, key = signing secret.
  - **Signing secret:** `hello-there-from-b12` (treat as secret in implementation).
  - Example: for the sample payload in the posting, digest is  
    `c5db257a56e3c258ec1162459c9a295280871269f4cf70146d2c9f1b52671d45`

- **Success:** HTTP 200 with body  
  `'{"success": true, "receipt": "your-submission-receipt"}'`  
  → **Print the receipt** in CI; copy/paste into the application form.

---

## Application form fields (from form)

| Field | Required | Notes |
|-------|----------|--------|
| First Name | * | |
| Last Name | * | |
| Email | * | Prefilled: wjohnwarne@gmail.com |
| Phone | | |
| Country | * | |
| Phone | (duplicate in form) | |
| Location (City) | * | “Locate me” option |
| Resume/CV | * | Attach or enter manually (pdf, doc, docx, txt, rtf) |
| Cover Letter | | Attach or enter manually |
| Education | | School, Degree; “Add another” |
| **Submission receipt/token from Python/CI exercise** | * | From technical challenge |
| LinkedIn Profile | * | |
| Github | * | |
| Website or Portfolio Link | * | |
| How did you hear about this job? | | |
| What stack are you most experienced with? Briefly describe how many years of full-time experience you have with each (e.g. Python: 4+ years; React: 7 years; etc.) | * | |
| What are your salary expectations for this position? | * | |

---

## Reference: example payload (from posting)

Pretty-printed (for readability only; submit compact, sorted, no extra whitespace):

```json
{
  "timestamp": "2026-01-06T16:59:37.571Z",
  "name": "Your name",
  "email": "you@example.com",
  "resume_link": "https://pdf-or-html-or-linkedin.example.com",
  "repository_link": "https://link-to-github-or-other-forge.example.com/your/repository",
  "action_run_link": "https://link-to-github-or-another-forge.example.com/your/repository/actions/runs/run_id"
}
```

Canonical (submit in this style):

`{"action_run_link":"https://link-to-github-or-another-forge.example.com/your/repository/actions/runs/run_id","email":"you@example.com","name":"Your name","repository_link":"https://link-to-github-or-other-forge.example.com/your/repository","resume_link":"https://pdf-or-html-or-linkedin.example.com","timestamp":"2026-01-06T16:59:37.571Z"}`
