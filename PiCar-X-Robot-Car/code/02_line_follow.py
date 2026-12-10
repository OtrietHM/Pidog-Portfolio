#!/usr/bin/env python3
"""
02_line_follow.py - Follow a dark line using the 3 grayscale sensors.

The grayscale module under the front bumper has 3 sensors (left, middle,
right). A dark line reflects less light, so its reading drops below the
calibrated reference value.

Before running, calibrate the sensors on your line and floor:
    sudo python3 ~/picar-x/example/calibration/grayscale_calibration.py

Run on the robot:
    sudo python3 02_line_follow.py
"""
import time

from picarx import Picarx

POWER = 10       # slow = more accurate on curves
STEER = 20       # steering angle for gentle corrections


def line_state(values, reference):
    """Return 'forward', 'left', 'right' or 'lost' from 3 sensor values."""
    on_line = [v < r for v, r in zip(values, reference)]  # [left, mid, right]
    if on_line[1]:
        return "forward"
    if on_line[0]:
        return "left"
    if on_line[2]:
        return "right"
    return "lost"


def main():
    px = Picarx()
    reference = getattr(px, "line_reference", [1000, 1000, 1000])
    last = "forward"
    try:
        while True:
            values = px.get_grayscale_data()
            state = line_state(values, reference)
            if state == "forward":
                px.set_dir_servo_angle(0)
                px.forward(POWER)
            elif state == "left":
                px.set_dir_servo_angle(-STEER)
                px.forward(POWER)
            elif state == "right":
                px.set_dir_servo_angle(STEER)
                px.forward(POWER)
            else:
                # lost the line: back up, steering toward where it was last seen
                px.set_dir_servo_angle(STEER if last == "left" else -STEER)
                px.backward(POWER)
            if state != "lost":
                last = state
            print(values, state)
            time.sleep(0.02)
    except KeyboardInterrupt:
        pass
    finally:
        px.set_dir_servo_angle(0)
        px.stop()


if __name__ == "__main__":
    main()
