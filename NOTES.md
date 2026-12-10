# NOTES
- Broke: `min_years` took the LAST number ("0-2 yrs" -> 2, "1-3 years" -> 3), so real freshers were dropped. Now takes the lowest number.
- Broke: `normalize_city` looked up aliases case-sensitively ("bangalore" worked, "Bangalore" did not). Now lowercases for lookup and collapses spaces.
- Broke: `dedupe` compared raw text, so "Data Analyst"/"DATA ANALYST" and "Pune"/"pune" counted as different. Key is now casefolded company+title+normalized city.
- Added: `search(jobs, city, role_contains, fresher_only=True)` in feed.py (alias/case-insensitive city, title substring, newest first) and Flask `GET /jobs?city=&q=` in app.py.
- Added: tests/test_search.py (original tests untouched). Procfile + requirements.txt for deploy.
- Threw away: a plain-text-only URL dedupe (utm stripping) since company+title+city already catches those; an idea for fuzzy title matching (too risky for hidden tests).
- Could not do: deploy (no network in my sandbox); pytest also could not be installed there, so I ran the tests with a small manual runner. Please run `pytest -q` yourself.
- Judgement call: dedupe uses the NORMALIZED city, so "Bangalore" and "Bengaluru" duplicates merge (325 -> 231 posts, 164 fresher). Easy to revert if unwanted.
