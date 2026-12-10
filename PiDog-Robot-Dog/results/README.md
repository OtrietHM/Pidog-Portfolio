# Results: Buddy / PiDog

## Recorded
- About 16 built-in actions tested after calibration (Oct 2026)
- LLM integration answered the team's questions (Nov 2026)
- One-command comedy show: intro, 10-step walk, sit, warm-up tricks, 3 LLM jokes, bow
- Instruction-pinning fix: the model kept its reply format past the ~20 messages where it used to fail
- Shutdown fix: Ctrl + C no longer freezes the terminal or crashes the servo library
- **Final demo:** [`../media/final_comedy_show_demo.mp4`](../media/final_comedy_show_demo.mp4) (full comedy show)
- Earlier test videos: [`../media/demo_walking.mp4`](../media/demo_walking.mp4), [`../media/demo_app_control.mp4`](../media/demo_app_control.mp4)

## Example show log
`run_show` prints a line for every step, for example:
```
[show] starting the comedy show
[show] say: Ladies and gentlemen, please welcome your host, Buddy! ...
[show] act: ('forward', 10)
[show] act: ('sit', 1)
...
[show] finished
```
Paste a real terminal log from a show run here (`show_log.txt`).

## Sensor demo logs
| File | Created by |
|---|---|
| `action_test_log.csv` | `code/sensor_demos/01_action_test.py` |
| `patrol_distance_log.csv` | `code/sensor_demos/02_patrol_avoid.py` |
