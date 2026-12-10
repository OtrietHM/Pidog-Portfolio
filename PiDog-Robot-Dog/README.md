# Buddy: An AI Robot Dog That Does Stand-Up Comedy

**Buddy** is a SunFounder PiDog V2 (Raspberry Pi, Robot HAT, 12 servos) that our team turned into a talking, joke-telling robot. It runs a **local language model** (Ollama, `llama3.2:1b`) entirely on the Pi, speaks with **Piper** text-to-speech, and turns the model's replies into real movement. Type **`start the show`** and Buddy walks to the "stage", does tricks, and performs three jokes the model writes on the spot.

## 🎬 Final demo: Buddy's comedy show

<p align="center">
  <img src="media/final_show_walk.gif" width="260" alt="Buddy walking to the stage">
  <img src="media/final_show_jokes.gif" width="260" alt="Buddy sitting and telling jokes">
</p>

▶️ **[Watch the full demo video (1.5 min, with sound)](media/final_comedy_show_demo.mp4)**: Buddy walks to the "stage", sits, warms up, and tells jokes written live by the language model.

Earlier tests: [first walk](media/demo_walking.mp4) · [phone app control](media/demo_app_control.mp4)
📑 Slides: [Buddy's comedy show (PDF)](docs/Buddy_Comedy_Show.pdf) · 📖 [Code walkthrough](code/buddy/CODE_WALKTHROUGH.md)

---

## 👥 Team (Group 4)

| Name | GitHub |
|---|---|
| Triet Le | [@OtrietHM](https://github.com/OtrietHM) |
| Kameron Walters | [@kameronwalters1](https://github.com/kameronwalters1) |
| Gerardo Nava | — |

We assembled, calibrated, programmed and tested Buddy together.

## Problem

Connecting a language model to a physical robot is risky: models are creative but unpredictable, and a robot can't do a "wrong" move safely the way a chatbot can print a wrong sentence. A **1-billion-parameter model** (small enough to run on a Raspberry Pi) is even less reliable at following instructions. Our goal was a robot dog that could:

1. Hold a conversation and react to its sensors **without an internet connection**
2. Turn the model's words into the right physical actions, and never into dangerous ones
3. Put on a full, repeatable performance from a single command

## Approach

| Part | What we built | Where |
|---|---|---|
| **Local AI stack** | Ollama `llama3.2:1b` (language) + Piper `en_US-ryan-low` (voice), all running on the Pi | `pidog_ai_final.py` |
| **Prompt design** | Short system prompt forcing a reply plus an `ACTIONS:` line chosen from an approved list | `pidog_ai_final.py` |
| **Small-model tuning** | 4 few-shot examples; reply length capped (`num_predict: 70`), `temperature: 0.7`; system prompt and examples **pinned** so they are never dropped from history | `pidog_ai_final.py` |
| **Words → actions** | Keyword match first, then the model's actions (only if valid), then a safe "stop". Step counts are parsed ("walk forward three") and capped at 10 | `buddy_voice_active_dog.py` |
| **Comedy show** | Fixed script for movements (10 sensor-checked steps, sit, 2 barks, wag); the LLM writes only the jokes | `buddy_voice_active_dog.py` |
| **Safety** | Allow-lists for actions, an ultrasonic check before every step, and a clean shutdown of the movement thread | `buddy_action_flow.py` |

### How a command flows

```
 typed text ──> "start the show"? ──yes──> scripted show ──> say / act / joke steps
                     │no                                          │
                     v                                            v
            local LLM (Ollama) ──> reply + ACTIONS: ──> filter (keywords + safe list)
                                                              │
                         Piper TTS (speaker) <────────────────┼────> movement thread ──> 12 servos
                                                              │
                         ultrasonic + touch sensors ──> sensor notes back to the LLM
```

### The show, step by step

| Step | What happens | Who decides |
|---|---|---|
| 1 Trigger | "start the show", "showtime", "do your show" or "stand-up comedy" | Code |
| 2 Intro | "Ladies and gentlemen, please welcome your host, Buddy!" | Script |
| 3 Walk | 10 forward steps, ultrasonic check before each one | Code |
| 4 Sit | Sits at center stage | Code |
| 5 Warm-up | Thank-you, two barks, tail wag | Script |
| 6 Jokes | Three jokes (robot dogs, batteries/Wi-Fi, cats) with a safe gesture | **Language model**, filtered |
| 7 Bow | "That's my time. You've been a great audience!" and a final wag | Script |

## Results

- ✅ Fully assembled and calibrated PiDog. About **16 built-in actions** tested after calibration
- ✅ Conversational LLM running **fully offline** on the Raspberry Pi, speaking out loud with Piper
- ✅ **One-command comedy show:** scripted, exact movement plus LLM-written jokes, recorded in the [final demo video](media/final_comedy_show_demo.mp4)
- ✅ **Fixed the "forgetting" problem:** without pinning, the model lost its instructions after about 20 messages and stopped using the reply format. Pinning keeps the format working in long chats
- ✅ **Fixed shutdown freezes:** quitting used to freeze the Pi's terminal and crash the servo library. The new `stop()` clears the queue and shuts the thread down cleanly or reports an error
- ✅ Safety by design: the model can only *choose* from approved actions, and during jokes only gestures (wag, nod, bark, shake head, pant, surprise, fluster)

## How to run

**Hardware:** SunFounder PiDog V2 kit, Raspberry Pi 4/5, charged battery. **OS:** Raspberry Pi OS 64-bit (Bookworm).

```bash
# 1. SunFounder libraries (on the Pi)
sudo apt update && sudo apt install -y git python3-pip python3-setuptools python3-smbus
cd ~ && git clone -b v2.0 https://github.com/sunfounder/robot-hat.git --depth 1
cd robot-hat && sudo python3 install.py
cd ~ && git clone -b picamera2 https://github.com/sunfounder/vilib.git --depth 1
cd vilib && sudo python3 install.py
cd ~ && git clone https://github.com/sunfounder/pidog.git --depth 1
cd pidog && sudo pip3 install . --break-system-packages
sudo bash ~/robot-hat/i2samp.sh          # enables the speaker
# Calibrate the servos once with SunFounder's calibration guide

# 2. Local language model
curl -fsSL https://ollama.com/install.sh | sh
ollama pull llama3.2:1b

# 3. Buddy
git clone https://github.com/OtrietHM/Triet-Le-AI-Robotics-Portfolio.git
cp Triet-Le-AI-Robotics-Portfolio/PiDog-Robot-Dog/code/buddy/*.py ~
sudo -v
cd ~ && python pidog_ai_final.py
# when Buddy is ready, type:  start the show
```

**Safety:** clear 2–3 m of flat floor and keep a hand near the power switch. **Ctrl + C** stops everything and returns Buddy to rest.

### Code in this folder

| Folder | Contents |
|---|---|
| [`code/buddy/`](code/buddy/) | **Team project code**: the three Buddy files and a full [code walkthrough](code/buddy/CODE_WALKTHROUGH.md) |
| [`code/sensor_demos/`](code/sensor_demos/) | Smaller practice scripts using the pidog library directly: action tester with CSV log, obstacle patrol, touch response |
| [`docs/`](docs/) | Code explanation PDF and the comedy show slide deck |

## Data access

No external dataset. The language model (`llama3.2:1b`) is downloaded with `ollama pull` and runs locally. Nothing is sent to the cloud. Sensor data comes from the robot itself. See [`data/Data_Access.md`](data/Data_Access.md).

## What I learned

- **Small models need structure, not long rules.** A short prompt plus few-shot examples worked far better than detailed instructions
- **Chat history is a resource.** Without pinning, a growing history pushed out the instructions, so it had to be managed deliberately
- **Never let an LLM drive hardware directly.** Keyword matching, allow-lists and safe defaults sit between the model and the servos
- **Threads need clean exits.** A movement thread that doesn't shut down cleanly can freeze the whole robot
- **Script what must be exact, generate what should be creative.** The show's movement is fixed and only the jokes come from the model
- Teamwork on hardware: assembly, calibration, coding and testing as Group 4

## Next steps

- Turn the wake word back on for hands-free voice control with better speech recognition
- Use the camera (`WITH_IMAGE`) so Buddy can react to who is in the audience
- Compare a slightly larger local model for joke quality against speed on the Pi

## Build photos

| | | |
|---|---|---|
| ![Mounting the Robot HAT](media/assembly_robot_hat_mount.jpg) | ![Servo legs](media/assembly_servo_legs.jpg) | ![Legs in progress](media/assembly_legs_in_progress.jpg) |
| Mounting the Robot HAT on the Pi | Attaching servo legs | Legs connected to the HAT |
| ![Body wired](media/pidog_body_wired.jpg) | ![Top view](media/pidog_top_view.jpg) | ![Finished](media/pidog_finished_side.jpg) |
| Body wired, before the head | Top view: touch sensor and HAT | Finished build |

---
*Group 4 team project by Triet Le, Kameron Walters and Gerardo Nava, Applied AI & Robotics program. Built on the open-source [SunFounder pidog](https://github.com/sunfounder/pidog) library, [Ollama](https://ollama.com) and [Piper](https://github.com/rhasspy/piper).*
