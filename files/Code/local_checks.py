"""Offline checks for the three design labs. Python 3, standard library only.

I used the four CSVs in the neighboring 'Offline checks' folder. This script
reads the sample data locally and makes no changes to the host or cloud.
"""
import csv
from decimal import Decimal
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "Offline checks"


def rows(name):
    with (DATA / (name + ".csv")).open(encoding="utf-8-sig", newline="") as f:
        table = csv.reader(f)
        next(table)  # Header
        return list(table)


def check(label, result, expected):
    if result != expected:
        raise ValueError(f"{label}: calculated {result!r}, expected {expected!r}")


def directory():
    # One departmental group per user. The model only covers group membership.
    records = rows("Directory-access-model")
    groups = {user: {"SG-" + dept} for user, dept, _, _ in records}
    baseline = {(user, share): result for user, _, share, result in records}

    def access():
        return {(user, share): "Allow" if "SG-" + share in groups[user] else "Deny"
                for user, share in baseline}

    check("Accounts", len(groups), 13)
    check("Account and share pairs", len(baseline), 52)
    check("Baseline", access(), baseline)
    groups["ohaddad"].remove("SG-Finance")
    changes = {k: v for k, v in access().items() if baseline[k] != v}
    check("Removed membership", changes, {("ohaddad", "Finance"): "Deny"})
    groups["ohaddad"].add("SG-Finance")
    check("Restored membership", access(), baseline)
    print(f"AD model | {len(baseline)} checks | {changes} | baseline restored")


def capacity():
    # Each VM has 4 GB of RAM. The host starts with 16 GB before overhead.
    disk = {"DEPLOY01": 80, "REF01": 64, "TARGET01": 64, "TARGET02": 64}
    for session, active, ram, left, total in rows("Windows-VM-capacity"):
        names = active.split(", ")
        check(session, set(names) - set(disk), set())
        used = 4 * len(names)
        check(session, (used, 16 - used, sum(disk.values())), (int(ram), int(left), int(total)))
        print(f"Hyper-V model | {session} | {16 - used} GB remaining before overhead")


def budget():
    budget_cents = 500
    for spend, forecast, *expected in rows("Azure-budget-model"):
        spend_cents = int(Decimal(spend) * 100)
        forecast_cents = int(Decimal(forecast) * 100)
        forecast_hit = forecast_cents >= budget_cents  # Local Python model
        flags = [2 * spend_cents >= budget_cents, spend_cents >= budget_cents, forecast_hit]
        check(f"Budget {spend}/{forecast}", ["Met" if f else "Below" for f in flags], expected)
        print(f"Budget model | spent {spend} | forecast {forecast} | forecast hit {forecast_hit}")


def policy():
    sizes = {"Standard_B1s", "Standard_B2pts_v2", "Standard_B2ats_v2"}
    allowed = denied = 0
    for sku, region, owner, result, details in rows("Azure-policy-model"):
        failed = []
        if sku not in sizes:
            failed.append("Size")
        if region != "eastus2":
            failed.append("Location")
        if not owner.strip():
            failed.append("Owner missing")
        check(sku, ("Denied" if failed else "Allowed", ", ".join(failed)), (result, details))
        if failed:
            denied += 1
        else:
            allowed += 1
    print(f"Policy model | {allowed} allowed | {denied} denied")


if __name__ == "__main__":
    directory()
    capacity()
    budget()
    policy()
