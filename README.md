# Triet Le, Kameron Walters, Gerardo Nava | Applied AI & Robotics Portfolio

I'm a student in the **Applied AI & Robotics** program at Houston City College. This portfolio features **Buddy**, a SunFounder PiDog robot dog that my team (Kameron Walters, Gerardo Nava and I) turned into a talking, joke-telling robot run by a local language model.

<p align="center">
  <img src="PiDog-Robot-Dog/media/final_show_walk.gif" width="240" alt="Buddy walking to the stage">
  <img src="PiDog-Robot-Dog/media/final_show_jokes.gif" width="240" alt="Buddy telling jokes">
</p>

<p align="center"><b>▶️ <a href="PiDog-Robot-Dog/media/final_comedy_show_demo.mp4">Watch the final demo video</a></b></p>

## Skills & technologies

| Area | Tools |
|---|---|
| **Programming** | Python, Git/GitHub, Linux command line |
| **Robotics** | Raspberry Pi, 12-servo quadruped control, ultrasonic and touch sensors, SunFounder Robot HAT, multithreaded movement queue |
| **AI / ML** | Local LLMs with Ollama (Llama 3.2), prompt design and few-shot examples, Piper text-to-speech |
| **Practices** | Sense → decide → act control loops, sensor calibration, safe shutdown, teamwork on hardware builds |

## Featured project

| Project | What it is | Highlights |
|---|---|---|
| ⭐ [**Buddy, the AI Robot Dog**](PiDog-Robot-Dog/) | SunFounder PiDog running a **local LLM** (Ollama `llama3.2:1b`) with Piper voice. Team project with **[Kameron Walters](https://github.com/kameronwalters1)** and **Gerardo Nava** | One-command **stand-up comedy show**, LLM replies turned into safe physical actions, fixes for prompt "forgetting" and shutdown freezes |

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
└── docs/                     elevator pitch
```

## Quick start

Buddy runs on a Raspberry Pi with the SunFounder libraries and Ollama installed. The full steps are in the [PiDog README](PiDog-Robot-Dog/#how-to-run).

```bash
git clone https://github.com/OtrietHM/Triet-Le-AI-Robotics-Portfolio.git
cp Triet-Le-AI-Robotics-Portfolio/PiDog-Robot-Dog/code/buddy/*.py ~
cd ~ && python pidog_ai_final.py      # then type: start the show
```

## Contact

- **GitHub:** [@OtrietHM](https://github.com/OtrietHM)
- **GitHub:** [@kameronwalter1](https://github.com/kameronwalters1)
