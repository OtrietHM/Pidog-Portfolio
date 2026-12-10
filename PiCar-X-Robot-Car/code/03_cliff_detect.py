#!/usr/bin/env python3
"""
03_cliff_detect.py - Stop and back away from table edges.

When the grayscale sensors point over an edge, almost no light reflects
back and the readings fall very low. PiCar-X treats that as a "cliff",
stops, and reverses.

Run on the robot (start well away from the edge and keep a hand ready!):
    sudo python3 03_cliff_detect.py
"""
import time

from picarx import Picarx

CLIFF_REFERENCE = [200, 200, 200]   # tune with grayscale_calibration.py
POWER = 20


def main():
    px = Picarx()
    px.set_cliff_reference(CLIFF_REFERENCE)
    try:
        while True:
            values = px.get_grayscale_data()
            if px.get_cliff_status(values):
                print("CLIFF! backing up", values)
                px.stop()
                px.backward(POWER)
                time.sleep(0.6)
                px.stop()
            else:
                px.forward(POWER)
            time.sleep(0.05)
    except KeyboardInterrupt:
        pass
    finally:
        px.stop()


if __name__ == "__main__":
    main()
