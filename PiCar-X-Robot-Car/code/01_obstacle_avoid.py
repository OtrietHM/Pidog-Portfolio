#!/usr/bin/env python3
"""
01_obstacle_avoid.py - PiCar-X drives forward and steers around obstacles.

Three distance zones from the front ultrasonic sensor:
  >= SAFE_CM            : drive straight
  DANGER_CM..SAFE_CM    : steer right while moving forward
  <  DANGER_CM          : reverse while steering left
Each reading is logged to ../results/avoid_log.csv.

Run on the robot:
    sudo python3 01_obstacle_avoid.py --seconds 60
"""
import argparse
import csv
import os
import time

from picarx import Picarx

POWER = 40
SAFE_CM = 40
DANGER_CM = 20
RESULTS_DIR = os.path.join(os.path.dirname(__file__), "..", "results")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--seconds", type=float, default=60)
    args = p.parse_args()
    os.makedirs(RESULTS_DIR, exist_ok=True)
    log_path = os.path.join(RESULTS_DIR, "avoid_log.csv")

    px = Picarx()
    try:
        with open(log_path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["t_seconds", "distance_cm", "action"])
            t0 = time.time()
            while time.time() - t0 < args.seconds:
                d = round(px.ultrasonic.read(), 2)
                if d < 0:            # failed reading -> keep last command
                    action = "invalid_reading"
                elif d >= SAFE_CM:
                    px.set_dir_servo_angle(0)
                    px.forward(POWER)
                    action = "straight"
                elif d >= DANGER_CM:
                    px.set_dir_servo_angle(30)
                    px.forward(POWER)
                    action = "steer_right"
                else:
                    px.set_dir_servo_angle(-30)
                    px.backward(POWER)
                    action = "reverse_left"
                    time.sleep(0.5)
                w.writerow([round(time.time() - t0, 2), d, action])
                print(f"{d:>7} cm  {action}")
                time.sleep(0.1)
    except KeyboardInterrupt:
        pass
    finally:
        px.set_dir_servo_angle(0)
        px.stop()
        print(f"Log saved to {log_path}")


if __name__ == "__main__":
    main()
