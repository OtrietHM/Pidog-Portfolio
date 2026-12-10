# Triet Le | Applied AI & Robotics Portfolio

I'm a student in the **Applied AI & Robotics** program at Houston City College. I build things that connect AI software to real hardware: robots that sense their surroundings, make decisions, and talk back.

<p align="center">
  <img src="PiDog-Robot-Dog/media/demo_walking.gif" width="320" alt="Buddy the robot dog walking">
</p>

## Skills & technologies

| Area | Tools |
|---|---|
| **Programming** | Python, Git/GitHub, Linux command line |
| **Robotics** | Raspberry Pi, servo and motor control, ultrasonic, touch and grayscale sensors, SunFounder Robot HAT |
| **AI / ML** | Local LLMs with Ollama (Llama 3.2), prompt design and few-shot examples, Piper text-to-speech, computer vision |
| **Practices** | Sense → decide → act control loops, sensor calibration, safe shutdown, teamwork on hardware builds |

## Featured projects

| Project | What it is | Highlights |
|---|---|---|
| ⭐ [**Buddy, the AI Robot Dog**](PiDog-Robot-Dog/) | SunFounder PiDog running a **local LLM** (Ollama `llama3.2:1b`) with Piper voice; team project | One-command **stand-up comedy show**, LLM replies turned into safe physical actions, fixes for prompt "forgetting" and shutdown freezes |
| [**PiCar-X Robot Car**](PiCar-X-Robot-Car/) | Self-driving Raspberry Pi car | Obstacle avoidance, line following, cliff detection |
| [**FridgeChef-Revival**](https://github.com/OtrietHM/FridgeChef-Revival) | Generative-AI app that turns what's in your fridge into recipes | Combines my earlier [FridgeVision](https://github.com/OtrietHM/fridge-vision) (food recognition) and [FridgeChef](https://github.com/OtrietHM/fridgechef) (recipe generation) projects; pitched as a startup idea |

## Repository structure

```
Triet-Le-AI-Robotics-Portfolio/
├── README.md                 ← you are here
├── PiDog-Robot-Dog/
│   ├── README.md             problem → approach → results → how to run
│   ├── requirements.txt
│   ├── code/buddy/           team code + CODE_WALKTHROUGH.md
│   ├── code/sensor_demos/    action test · obstacle patrol · touch response
│   ├── docs/                 code explanation PDF + comedy show slides
│   ├── data/Data_Access.md
│   ├── results/              CSV logs written by the scripts
│   └── media/                build photos, demo videos and GIFs
├── PiCar-X-Robot-Car/
│   ├── README.md
│   ├── requirements.txt
│   ├── code/                 01_obstacle_avoid · 02_line_follow · 03_cliff_detect
│   ├── data/Data_Access.md
│   ├── results/
│   └── media/
└── docs/                     elevator pitch
```

## Quick start

Every robot project runs on a Raspberry Pi with the SunFounder libraries installed. The full steps are in each project's README.

```bash
git clone https://github.com/OtrietHM/Triet-Le-AI-Robotics-Portfolio.git
cp Triet-Le-AI-Robotics-Portfolio/PiDog-Robot-Dog/code/buddy/*.py ~
cd ~ && python pidog_ai_final.py      # then type: start the show
```

## Contact

- **GitHub:** [@OtrietHM](https://github.com/OtrietHM)
- **LinkedIn:** [linkedin.com/in/YOUR-LINKEDIN](https://www.linkedin.com/in/YOUR-LINKEDIN)
- **Email:** your.email@example.com
