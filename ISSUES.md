# BlogBase — Open Issues

File each of these as an individual GitHub Issue in your org repo, with the
label and title shown. Points are for organizer reference (judging rubric).

---

### #1 — SQL Injection in search
**Label:** `security` `help wanted`
**Points:** 3 (hard)
The search endpoint builds its SQL query using an f-string with raw user
input. Try searching `' OR '1'='1` and see what happens. Fix it using
parameterized queries.

### #2 — Login accepts any password
**Label:** `security` `bug`
**Points:** 3 (hard)
The login route looks up the user by username but never actually verifies
the password against it. Any password logs you in as any existing user.
Fix the check (bonus: hash passwords properly instead of storing plaintext).

### #3 — N+1 query on homepage
**Label:** `performance`
**Points:** 2 (medium)
The homepage runs a separate SQL query per post just to count its comments.
Replace this with a single query (JOIN + GROUP BY, or similar).

### #4 — Stored XSS in post body
**Label:** `security` `bug`
**Points:** 3 (hard)
Post bodies are rendered with the `|safe` Jinja filter, which disables
HTML escaping. Any post containing a `<script>` tag would execute in every
visitor's browser. Remove `|safe` and confirm posts still render correctly.

### #5 — No pagination on homepage
**Label:** `performance` `enhancement`
**Points:** 2 (medium)
All posts load on every visit to `/`. Add basic pagination (e.g. `?page=1`,
10 posts per page).

### #6 — Visiting a missing post crashes the app
**Label:** `bug`
**Points:** 2 (medium)
Visiting `/post/9999` (a non-existent ID) throws a 500 error instead of a
friendly 404 page. Add a check and a proper error page.

### #7 — Like button doesn't persist
**Label:** `bug`
**Points:** 2 (medium)
Clicking "Like" appears to work but the count resets on refresh — the new
value is never saved back to the database.

### #8 — No mobile/responsive layout
**Label:** `ui/ux` `accessibility`
**Points:** 2 (medium)
The site has no responsive CSS at all. Add basic responsive behavior for
narrow screens (e.g. a media query, flexible nav).

### #9 — Low contrast search box
**Label:** `ui/ux` `accessibility` `good first issue`
**Points:** 1 (easy)
The search input text is barely visible (light grey on light grey). Fix
the color contrast in `static/style.css`.

### #10 — Page title never changes
**Label:** `good first issue` `enhancement`
**Points:** 1 (easy)
Every page shows the same `<title>BlogBase</title>` regardless of which
page you're on. Make it dynamic per page (e.g. "Post Title — BlogBase").

### #11 — Broken login link (typo)
**Label:** `good first issue` `bug`
**Points:** 1 (easy)
The CSS class on the login link is misspelled (`loing-link` instead of
`login-link`), so its intended style never applies. Fix the typo.

### #12 — Footer shows wrong year
**Label:** `good first issue` `documentation`
**Points:** 1 (easy)
The footer is hardcoded to "2022" instead of showing the current year
dynamically.

---

## 👻 Mystery Bug (not listed publicly)
There is one additional undocumented bug in this repo not listed here.
Hint: it's related to comments. Find it for bonus points.
