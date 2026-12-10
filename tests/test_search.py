from jobfeed.feed import load, search, fresher_feed

JOBS = load("data/jobs.json")

def test_city_alias_and_case():
    assert search(JOBS, city="bangalore") == search(JOBS, city="Bengaluru")
    assert all(j["city"] == "Pune" for j in search(JOBS, city="pune"))

def test_role_and_sorted():
    r = search(JOBS, role_contains="ANALYST")
    assert all("analyst" in j["title"].lower() for j in r)
    assert [j["posted_on"] for j in r] == sorted((j["posted_on"] for j in r), reverse=True)

def test_fresher_only_flag():
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))
