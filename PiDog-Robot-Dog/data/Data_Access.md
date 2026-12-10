# Data Access: Buddy / PiDog

No external dataset is needed.

| Data / model | Source | Notes |
|---|---|---|
| Language model `llama3.2:1b` | `ollama pull llama3.2:1b` | ~1.3 GB download, runs locally on the Pi. No internet needed after download |
| Voice `en_US-ryan-low` | Piper TTS voice | Speech is generated on the Pi |
| Sensor notes (ultrasonic, touch) | PiDog's own sensors | Sent to the model as messages like `<<<Touch sensor touched>>>` |
| Action test log | `code/sensor_demos/01_action_test.py` | saved to `results/action_test_log.csv` |
| Patrol distance log | `code/sensor_demos/02_patrol_avoid.py` | saved to `results/patrol_distance_log.csv` |

Conversations are not saved, and no API keys are used.
