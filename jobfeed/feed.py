"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re
from datetime import date, datetime

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.casefold(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        # Treat capitalization differences as the same post. The URL is
        # intentionally not part of this key, so tracking query parameters
        # cannot create a second copy of an otherwise identical listing.
        k = tuple(j[field].strip().casefold() for field in ("company", "title", "city"))
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def _posted_sort_key(job):
    """Return a sortable date for newest-first ordering, tolerating bad dates."""
    value = job.get("posted_on") or job.get("posted_at") or job.get("date") or ""
    if isinstance(value, (date, datetime)):
        return value.isoformat()
    return str(value)


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city and title text, then return newest listings first."""
    results = []
    city_query = normalize_city(city).casefold() if city else None
    role_query = role_contains.strip().casefold() if role_contains else None

    for job in dedupe(jobs):
        normalized_city = normalize_city(job["city"])
        if city_query and normalized_city.casefold() != city_query:
            continue
        if role_query and role_query not in job["title"].casefold():
            continue
        if fresher_only and not is_fresher(job):
            continue
        results.append(dict(job, city=normalized_city))

    return sorted(results, key=_posted_sort_key, reverse=True)
