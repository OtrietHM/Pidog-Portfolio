# Buddy: Team Code (Group 4)

Buddy runs on the SunFounder PiDog. **The original SunFounder files were left untouched.** All of our changes are in these three files:

| File | What it does |
|---|---|
| `pidog_ai_final.py` | Main program: connects the local LLM (Ollama, `llama3.2:1b`), Piper text-to-speech, the system prompt and the few-shot tuning block |
| `buddy_voice_active_dog.py` | Voice and command handling (`parse_response`), plus the comedy show (`think`, `run_show`, `show_say`, `show_act`, `show_joke`) |
| `buddy_action_flow.py` | Movement thread with an action queue and the safe `stop()` shutdown |

📖 A section-by-section explanation is in [`CODE_WALKTHROUGH.md`](CODE_WALKTHROUGH.md).

## How to run

```bash
# One-time setup on the Raspberry Pi (after the SunFounder pidog install)
curl -fsSL https://ollama.com/install.sh | sh
ollama pull llama3.2:1b
# Copy the three files above into your home folder (~), next to the SunFounder examples

# Run
sudo -v                       # refresh admin rights so the hardware libraries start
cd ~ && python pidog_ai_final.py
# wait until Buddy is ready, then type:
start the show
```

**Safety:** clear 2–3 m of flat floor and keep a hand near the power switch. Press **Ctrl + C** at any time. The safe shutdown clears queued moves and returns Buddy to rest.
