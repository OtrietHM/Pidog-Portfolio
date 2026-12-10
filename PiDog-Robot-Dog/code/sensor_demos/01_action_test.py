#!/usr/bin/env python3
"""
01_action_test.py - Run PiDog's built-in actions one by one and log the results.

Why: after assembly and servo calibration, we needed a repeatable way to check
that every leg, head and tail servo moves correctly. This script runs each
action, times it, and saves a pass/fail log to ../results/action_test_log.csv.

Run on the robot (Raspberry Pi):
    sudo python3 01_action_test.py
    sudo python3 01_action_test.py --speed 60 --actions sit stand wag_tail
"""
import argparse
import csv
import os
import time
from datetime import datetime

from pidog import Pidog

# Actions that ship with the SunFounder pidog library.
DEFAULT_ACTIONS = [
    "stand", "sit", "lie", "lie_with_hands_out", "half_sit",
    "forward", "backward", "turn_left", "turn_right", "trot",
    "stretch", "push_up", "doze_off", "nod_lethargy",
    "shake_head", "tilting_head", "head_up_down", "wag_tail",
]

RESULTS_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "results")


def run_tests(dog, actions, speed, steps):
    rows = []
    for name in actions:
        start = time.time()
        try:
            dog.do_action(name, step_count=steps, speed=speed)
            dog.wait_all_done()
            status, error = "PASS", ""
        except Exception as e:  # unknown action name, servo error, etc.
            status, error = "FAIL", str(e)
        seconds = round(time.time() - start, 2)
        print(f"{name:<20} {status}  {seconds:>5}s  {error}")
        rows.append({"action": name, "status": status, "seconds": seconds,
                     "speed": speed, "steps": steps, "error": error})
        time.sleep(0.5)
        # return to a neutral pose between tests so failures don't cascade
        dog.do_action("stand", speed=70)
        dog.wait_all_done()
    return rows


def save_log(rows):
    os.makedirs(RESULTS_DIR, exist_ok=True)
    path = os.path.join(RESULTS_DIR, "action_test_log.csv")
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    passed = sum(r["status"] == "PASS" for r in rows)
    print(f"\n{passed}/{len(rows)} actions passed - log saved to {path}")
    print(f"Run finished {datetime.now():%Y-%m-%d %H:%M}")


def main():
    p = argparse.ArgumentParser(description="PiDog action test")
    p.add_argument("--speed", type=int, default=80, help="0-100")
    p.add_argument("--steps", type=int, default=2, help="repetitions per action")
    p.add_argument("--actions", nargs="*", default=DEFAULT_ACTIONS)
    args = p.parse_args()

    dog = Pidog()
    try:
        dog.do_action("stand", speed=70)
        dog.wait_all_done()
        rows = run_tests(dog, args.actions, args.speed, args.steps)
        save_log(rows)
    except KeyboardInterrupt:
        print("\nStopped by user")
    finally:
        dog.do_action("lie", speed=50)
        dog.wait_all_done()
        dog.close()


if __name__ == "__main__":
    main()
