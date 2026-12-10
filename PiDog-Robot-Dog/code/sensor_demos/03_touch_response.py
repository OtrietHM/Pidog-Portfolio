#!/usr/bin/env python3
"""
03_touch_response.py - Pet PiDog's head and it reacts like a dog.

Uses the dual touch sensor on top of the head:
  * 'N'                  -> no touch: calm pink breathing light
  * 'L' / 'R'            -> one-side touch: tilt head toward that side
  * 'LS' / 'RS' (swipe)  -> petting: wag tail, nod, purple light

Run on the robot:
    sudo python3 03_touch_response.py
"""
import time

from pidog import Pidog


def main():
    dog = Pidog()
    try:
        dog.do_action("sit", speed=70)
        dog.wait_all_done()
        print("Touch or stroke PiDog's head. Ctrl+C to quit.")
        while True:
            touch = dog.dual_touch.read()
            if touch == "N":
                dog.rgb_strip.set_mode("breath", "pink", bps=0.5)
            elif touch in ("LS", "RS"):
                print("petted!")
                dog.rgb_strip.set_mode("listen", "#8A2BE2", bps=0.35)
                dog.do_action("wag_tail", step_count=8, speed=90)
                dog.do_action("head_up_down", step_count=1, speed=70)
                dog.wait_all_done()
            elif touch == "L":
                dog.do_action("tilting_head_left", speed=80)
                dog.wait_all_done()
            elif touch == "R":
                dog.do_action("tilting_head_right", speed=80)
                dog.wait_all_done()
            time.sleep(0.1)
    except KeyboardInterrupt:
        pass
    finally:
        dog.do_action("lie", speed=50)
        dog.wait_all_done()
        dog.close()


if __name__ == "__main__":
    main()
