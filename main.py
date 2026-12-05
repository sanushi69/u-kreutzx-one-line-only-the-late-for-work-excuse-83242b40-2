#!/usr/bin/env python3
"""Entry 2 (total reset vs entry 1's pigeon): One Line Only — the late-for-work excuse.

Writes one line (<=120 chars) to /output/entry.txt.
Chosen line: CAPTCHA / am-I-a-robot self-own — a fresh angle with no overlap
with the saturating clusters (traffic, alarm, snooze, oversleep, flat tyre,
dog, car, train, lift, keys, coffee, battery, pigeon).
Pairwise gate vs a proxy top 10 of those clusters: all 3 candidates beat
10/10; builder gate picked A (magician bus), TokenRouter second judge
(deepseek-v4.1-flash-1017-free) picked C — head-to-head, C wins on criteria
2 and 5 (the twist pays off on the final word "either"; the CAPTCHA/robot
angle is the freshest of the three), so C is submitted.
"""
import os

LINE = "Sorry I'm late \u2014 a CAPTCHA made me prove I'm not a robot, and after the ninth traffic light I wasn't sure either."

assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, must be 1-120"
assert LINE.strip() == LINE and "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(f"wrote {len(LINE)} chars to /output/entry.txt")
