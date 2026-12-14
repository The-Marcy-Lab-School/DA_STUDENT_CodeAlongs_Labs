#!/usr/bin/env python3
"""Lookups Matter: see DataChallengeOverview&Steps.md for the steps."""

import csv
#from pathlib import Path
#import time
#from datetime import date, time, datetime, timedelta

DATA_FILE = "../../data/member_directory.csv"
CHECKINS_FILE = "../../data/door_checkins.txt"

with open(DATA_FILE, newline="") as f:
    members = list(csv.DictReader(f))


def find_linear(members, member_id):
    comparisons = 0
    for row in members:
        comparisons += 1
        if row["member_id"] == member_id:
            return row, comparisons
    return None, comparisons


row, count = find_linear(members, "M1150")
print("members in the directory:", len(members))
if row:
    print("found:", row["name"], "at", row["home_branch"])
else:
    print("found: None")
print("comparisons:", count)

# Step 2: Total the Comparisons for All 20 Swipes in `door_checkins.txt`
with open(CHECKINS_FILE, newline="") as f:
    swipes = f.read().splitlines()

linear_total = 0
not_members = 0

for member_id in swipes:
    row, count = find_linear(members, member_id)
    name = row["name"] if row else "NOT A MEMBER"
    print(member_id, name, count)
    linear_total += count
    if row is None:
        not_members += 1

print("swipes:", len(swipes), "| not members:", not_members)
print("linear total comparisons:", linear_total)

# Step 2, answer 1:
# Linear search checks rows one by one until it finds a match or hits the end, so missing or late IDs cost the most comparisons.
# Step 2, answer 2:
# Total linear comparisons equals the sum of comparisons across all 20 swipes, and `not_members` counts swipes with no matching row.


# Step 3: Build `members_by_id` and Find the Swipe Where It Pays Off
members_by_id = {}
build_steps = 0

for row in members:
    members_by_id[row["member_id"]] = row
    build_steps += 1


def find_dict(members_by_id, member_id):
    return members_by_id.get(member_id), 1


print("build cost:", build_steps, "| keys in the dict:", len(members_by_id))

linear_running = 0
dict_running = build_steps
pays_off_at = None
swipe_number = 0

for member_id in swipes:
    swipe_number += 1
    _, linear_count = find_linear(members, member_id)
    _, dict_count = find_dict(members_by_id, member_id)
    linear_running += linear_count
    dict_running += dict_count
    print(swipe_number, member_id, linear_running, dict_running)
    if pays_off_at is None and dict_running < linear_running:
        pays_off_at = swipe_number

print("dict pays off at swipe:", pays_off_at)
print("morning totals | linear:", linear_running, "| dict:", dict_running)

# Step 3, answer 1:
# Building `members_by_id` costs one step per member up front (`build_steps`), then each lookup takes ~1 step instead of scanning the list.
# Step 3, answer 2:
# `pays_off_at` is the first swipe where `dict_running` (build cost + 1 per swipe) drops below `linear_running`.
# Step 3, answer 3:
# A dict fits fast ID lookups when you query repeatedly; a list is fine for a one-off scan with zero upfront build cost.


# Step 4: Test an AI Speed Claim Against Your Totals and Write a Verdict
ai_claim = "Using a dictionary makes checking door swipes faster than linear search because each lookup takes 1 step instead of scanning the member list."
print("AI CLAIM:", ai_claim)

_, front_count = find_linear(members, swipes[0])
_, absent_count = find_linear(members, "M1313")
ratio = round(linear_running / dict_running, 1)

print("one front-of-file swipe | linear:", front_count, "| dict: 1")
print("one non-member swipe | linear:", absent_count, "| dict: 1")
print("whole morning | linear:", linear_running, "| dict:", dict_running, "| ratio:", ratio)

verdict = "Partial / depends on volume: dict beats linear overall once build cost is covered, though single front-of-list checks are close."
print("VERDICT:", verdict)

# Step 4, answer 1:
# AI claim directly against `front_count`, `absent_count`, and the morning totals/ratio rather than taking speed claims at face value.
# Step 4, answer 2:
# If an AI output misses edge cases, exaggerates speedup without build cost, or lacks evidence, flag it as unverified or incorrect per the rubric.
