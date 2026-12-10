#!/usr/bin/env python3
"""
02_patrol_avoid.py - Walk forward, stop and bark when something is close.

Sensing -> decision -> action loop:
  * ultrasonic sensor (in the head) measures distance every cycle
  * > SAFE_CM      : keep walking, white "breathing" light
  * < DANGER_CM    : stop, red light, bark, back up and turn
Distances are also logged to ../results/patrol_distance_log.csv so the
behaviour can be graphed afterwards.

Run on the robot:
    sudo python3 02_patrol_avoid.py --minutes 1
"""
import argparse
import csv
import os
import time

from pidog import Pidog

DANGER_CM = 15     # closer than this = obstacle
MIN_VALID_CM = 2   # sensor range is ~2-400 cm; smaller readings are noise
RESULTS_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "results")


def read_distance(dog):
    d = dog.ultrasonic.read_distance()
    return round(d, 1) if d and d >= MIN_VALID_CM else None


def react_to_obstacle(dog):
    dog.body_stop()
    dog.rgb_strip.set_mode("bark", "red", bps=2)
    dog.do_action("head_bark", step_count=1, speed=90)
    dog.wait_all_done()
    dog.do_action("backward", step_count=2, speed=90)
    dog.do_action("turn_left", step_count=3, speed=90)
    dog.wait_all_done()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--minutes", type=float, default=1.0)
    args = p.parse_args()

    os.makedirs(RESULTS_DIR, exist_ok=True)
    log_path = os.path.join(RESULTS_DIR, "patrol_distance_log.csv")

    dog = Pidog()
    obstacles = 0
    try:
        dog.do_action("stand", speed=80)
        dog.wait_all_done()
        end = time.time() + args.minutes * 60
        with open(log_path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["t_seconds", "distance_cm", "state"])
            t0 = time.time()
            while time.time() < end:
                d = read_distance(dog)
                if d is not None and d < DANGER_CM:
                    state = "obstacle"
                    obstacles += 1
                    react_to_obstacle(dog)
                else:
                    state = "walking"
                    dog.rgb_strip.set_mode("breath", "white", bps=0.5)
                    dog.do_action("forward", step_count=2, speed=98)
                w.writerow([round(time.time() - t0, 2), d, state])
                print(f"distance={d} cm  state={state}")
                time.sleep(0.1)
    except KeyboardInterrupt:
        pass
    finally:
        print(f"Obstacles handled: {obstacles}. Log: {log_path}")
        dog.body_stop()
        dog.do_action("lie", speed=50)
        dog.wait_all_done()
        dog.close()


if __name__ == "__main__":
    main()
