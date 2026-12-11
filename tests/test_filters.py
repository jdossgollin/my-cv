"""Tests for the Jinja filters that group and sort CV entries."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT_DIR / "scripts"))

import filters  # noqa: E402


def _session(session: str, date: str, role: str = "Co-Convener") -> dict:
    return {
        "role": role,
        "session": session,
        "event": "American Geophysical Union Fall Meeting",
        "location": "New Orleans, LA",
        "date": date,
    }


def test_group_sessions_merges_parts_of_one_series():
    entries = [
        _session("NH31A - Advances in Urban Flood Risk I Oral", "2025-12-17"),
        _session("NH32A - Advances in Urban Flood Risk II Oral", "2025-12-17"),
        _session("NH43C - Advances in Urban Flood Risk IV Poster", "2025-12-18"),
    ]
    (g,) = filters.group_sessions(entries)
    assert g["series"] == "Advances in Urban Flood Risk"
    assert g["n"] == 3
    assert g["codes"] == ["NH31A", "NH32A", "NH43C"]


def test_group_sessions_counts_repeated_code_once_in_codes():
    entries = [
        _session("H45V - Water and Society III Poster", "2021-12-16", role="Chair"),
        _session("H45V - Water and Society Poster Summary Session", "2021-12-16", role="Chair"),
    ]
    (g,) = filters.group_sessions(entries)
    assert g["n"] == 2
    assert g["codes"] == ["H45V"]


def test_group_sessions_keeps_different_years_and_uncoded_entries_apart():
    entries = [
        _session("Student Research Symposium", "2017-10-12", role="Student Organizer"),
        _session("Student Research Symposium", "2018-10-12", role="Student Organizer"),
        _session("NH53 -- Emerging Needs for Climate Services", "2019-12-11"),
    ]
    groups = filters.group_sessions(entries)
    assert [g["date"][:4] for g in groups] == ["2019", "2018", "2017"]
    assert groups[0]["series"] == "Emerging Needs for Climate Services"
    assert all(g["n"] == 1 for g in groups)


def test_sort_by_term_orders_fall_before_spring_within_a_year():
    teams = [
        {"year": "2025", "period": "2024-2025"},
        {"year": "2025", "period": "Spring 2025"},
        {"year": "2025", "period": "Fall 2025"},
        {"year": "2026", "period": "Spring 2026"},
    ]
    periods = [t["period"] for t in filters.sort_by_term(teams)]
    assert periods == ["Spring 2026", "Fall 2025", "2024-2025", "Spring 2025"]


def test_sum_awards_skips_in_kind_and_missing_amounts():
    grants = [
        {"total_award": "80000"},
        {"total_award": "20000", "in_kind": "true"},
        {"in_kind": "true"},
        {"total_award": "7500"},
    ]
    assert filters.sum_awards(grants) == 87500
