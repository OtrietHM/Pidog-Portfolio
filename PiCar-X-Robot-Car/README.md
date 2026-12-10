# PiCar-X: Self-Driving Robot Car

A **SunFounder PiCar-X** (Raspberry Pi + Robot HAT, steering servo, two drive motors, pan-tilt camera, ultrasonic sensor and 3 grayscale sensors) programmed in Python for obstacle avoidance, line following and edge detection.

<p align="center">
  <img src="media/picarx_front.jpg" width="320" alt="PiCar-X front view">
  <img src="media/picarx_side.jpg" width="380" alt="PiCar-X side view">
</p>

## Problem

A small autonomous vehicle has to answer three questions all the time: *Is something in front of me? Where is my path? Am I about to fall off something?* This project answers each one with a different sensor.

## Approach

| Script | Sensor | Behaviour |
|---|---|---|
| [`01_obstacle_avoid.py`](code/01_obstacle_avoid.py) | Ultrasonic | 3 distance zones: drive straight, steer away, or reverse. Logs every reading to CSV |
| [`02_line_follow.py`](code/02_line_follow.py) | 3× grayscale | Follows a dark tape line and recovers when it loses the line |
| [`03_cliff_detect.py`](code/03_cliff_detect.py) | 3× grayscale | Detects a table edge (very low reflection) and backs up |

All three use the same **sense → decide → act** loop as my [PiDog project](../PiDog-Robot-Dog/), and all stop the motors safely on Ctrl + C.

## Results

- ✅ Assembled and wired the PiCar-X (photos above)
- 📊 `01_obstacle_avoid.py` writes `results/avoid_log.csv` (time, distance, action) for analysis
- 🎥 Demo videos: _add to `media/` when recorded_

## How to run

```bash
# On the Raspberry Pi
sudo apt update && sudo apt install -y git python3-pip python3-setuptools python3-smbus
cd ~ && git clone -b v2.0 https://github.com/sunfounder/robot-hat.git --depth 1
cd robot-hat && sudo python3 install.py
cd ~ && git clone -b picamera2 https://github.com/sunfounder/vilib.git --depth 1
cd vilib && sudo python3 install.py
cd ~ && git clone -b v2.0 https://github.com/sunfounder/picar-x.git --depth 1
cd picar-x && sudo python3 install.py

# Calibrate servos and grayscale sensors with SunFounder's calibration scripts, then:
git clone https://github.com/OtrietHM/Triet-Le-AI-Robotics-Portfolio.git
cd Triet-Le-AI-Robotics-Portfolio/PiCar-X-Robot-Car/code
sudo python3 01_obstacle_avoid.py --seconds 60
sudo python3 02_line_follow.py
sudo python3 03_cliff_detect.py
```

## Data access

No external dataset. The car's sensors generate all data, and `01_obstacle_avoid.py` saves it to [`results/`](results/). See [`data/Data_Access.md`](data/Data_Access.md).

## What I learned

- Sensor thresholds have to be calibrated on the actual floor and lighting
- Driving slowly makes line following far more reliable on curves
- Ackermann steering (front-wheel steer) behaves differently from the differential turning on simpler robots

## Next steps

- Camera-based lane following and colour tracking with `vilib`
- Combine line following with obstacle stopping in one program
- Plot `avoid_log.csv` to tune the safe and danger distances

---
*Built on the open-source [SunFounder picar-x](https://github.com/sunfounder/picar-x) library.*
