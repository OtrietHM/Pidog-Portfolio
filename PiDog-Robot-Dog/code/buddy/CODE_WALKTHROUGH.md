# Buddy the AI Robot Dog: Code Walkthrough

Buddy is a SunFounder PiDog that reads typed (or spoken) commands, replies with a **local language model** (Ollama, `llama3.2:1b`), speaks with **Piper** text-to-speech, and performs physical actions such as sit, stand, push up, wag tail, bark and walking forward. One command, **`start the show`**, makes Buddy walk to a "stage", do a few tricks, and tell stand-up jokes written by the language model.

Each section shows the code first, then an explanation. All of our changes are in `pidog_ai_final.py`, `buddy_voice_active_dog.py` and `buddy_action_flow.py`.

---

## 1. Main program configuration (`pidog_ai_final.py`)

```python
from pidog.llm import Ollama as LLM
llm = LLM(ip="localhost", model="llama3.2:1b")
tts = Piper(model="en_US-ryan-low")
STT_LANGUAGE = "en-us"
WAKE_ENABLE = False        # voice wake word off: typing mode
KEYBOARD_ENABLE = True
WITH_IMAGE = False
WAKE_WORD = [f"hey {NAME.lower()}"]
```

This connects the three AI pieces. The language model runs **locally on the Pi** through Ollama, so no internet connection is needed. Piper turns the model's text into speech. The wake word is off and keyboard input is on, so commands are typed instead of spoken. That avoided speech-recognition mistakes during testing. The camera is off because Buddy only needs text and movement here.

### System prompt

```text
You are Buddy, a funny robot dog. Reply with one or two short sentences. Never use asterisks.
Then, on a new line, write ACTIONS: followed by actions chosen ONLY from this list: forward,
backward, lie, stand, sit, bark, bark harder, pant, howling, wag tail, stretch, push up,
scratch, handshake, high five, lick hand, shake head, relax neck, nod, think, recall,
head down, fluster, surprise. Always include the ACTIONS line.
Sometimes the user message is a sensor note like <<<Ultrasonic sense too close>>> or
<<<Touch sensor touched>>>. React to it in character with a short sentence and a fitting action.
```

This sets Buddy's personality and forces a fixed reply format: a short spoken sentence, then an `ACTIONS:` line naming moves from an approved list. The program reads that line to decide what the body does. The prompt is short on purpose, because the small 1-billion-parameter model ignores long instructions.

## 2. Making the small model reliable (tuning block)

```python
for _u, _a in [("please sit down", "Sitting like a good boy!\nACTIONS: sit"),
               ("do some push ups", "Watch these mighty paws!\nACTIONS: push up"),
               ("how are you?", "Battery full and tail wagging!\nACTIONS: wag tail"),
               ("tell me a joke", "Why do robot dogs love Wi-Fi? Great fetch speeds!\nACTIONS: nod")]:
    llm.add_message("user", _u)
    llm.add_message("assistant", _a)
llm.set("options", {"num_predict": 70, "temperature": 0.7})
llm.set_max_messages(100)
_pinned = list(llm.messages)
_orig_prompt = llm.prompt

def _pinned_prompt(msg, *args, **kwargs):
    recent = [m for m in llm.messages if not any(m is q for q in _pinned)][-8:]
    llm.messages = _pinned + recent
    return _orig_prompt(msg, *args, **kwargs)

llm.prompt = _pinned_prompt
```

Small models follow examples better than rules, so this adds four **few-shot examples** showing the exact reply format. `num_predict: 70` caps reply length and `temperature: 0.7` keeps replies lively but not random. `_pinned_prompt` **pins** the system prompt and examples so they are never dropped as the chat grows. Only the 8 most recent exchanges are kept after them. Before this fix, the instructions were lost after about 20 messages and the model stopped formatting its replies.

## 3. Turning words into robot actions (`parse_response` in `buddy_voice_active_dog.py`)

Runs every time the model replies. In priority order:

1. **Keyword match first.** The user's words are checked against patterns ("push up", "wag tail", "sit", "stand", "lie", "bark"/"speak", "howl", "stretch", "high five", "handshake", "forward", "back"). A match picks the action directly, which is more dependable than trusting a 1B model.
2. **Step counts.** For forward/backward, a number in the command ("5", "three", "a few", "several", capped at 10) sets how many times to repeat, since one forward action is one step.
3. **Model's actions as a fallback.** If no keyword matched, the actions from the model's `ACTIONS:` line are used, but only if they are valid robot actions. Invalid names are discarded.
4. **Safe default.** If nothing valid is found, Buddy simply stops.
5. **Clean speech.** Text in asterisks (`*wags tail*`) and extra spaces are removed so Piper only speaks natural sentences. Sensor notes starting with `<<<` skip the keyword step, so the model reacts to them in character.

## 4. Safe shutdown (`buddy_action_flow.py`)

```python
def stop(self):
    self.thread_running = False
    if self.thread is not None:
        try:
            while True:
                self.action_queue.get_nowait()
        except Empty:
            pass
        self.action_queue.put(None)
        self.thread.join(timeout=10)
        if self.thread.is_alive():
            raise RuntimeError("Movement thread did not stop; hardware cleanup needs attention")
```

The robot moves on a background thread that works through a queue of actions. This clears waiting actions, sends a stop signal, and waits up to 10 s for the thread to finish. If the thread won't stop, it raises an error instead of hanging. **Before this fix, quitting could freeze the Pi's terminal and crash the servo library.**

## 5. The stand-up comedy show (`buddy_voice_active_dog.py`)

The movements are fixed in code so they are exact (exactly 10 steps, exactly 2 barks). Only the jokes come from the language model.

### 5.1 Settings and script

```python
SHOW_PATTERN = r"\b(start the show|show ?time|do your show|stand[- ]?up comedy)\b"
WALK_STEPS = 10   # steps from the start spot to the "stage"
BARKS = 2
SAFE_JOKE_ACTIONS = ["wag tail", "nod", "bark", "shake head", "pant", "surprise", "fluster"]
JOKE_PROMPTS = [
    "Tell the crowd your first short joke, about being a robot dog.",
    "Tell the crowd your second short joke, about batteries or Wi-Fi.",
    "Tell the crowd your last short joke, about cats.",
]

def show_routine(self):
    return [
        ("say", "Ladies and gentlemen, please welcome your host, Buddy! I'm heading to the stage now."),
        ("act", ["forward"] * self.WALK_STEPS),
        ("act", ["sit"]),
        ("say", "Thank you, thank you! Let me warm up with a couple of tricks."),
        ("act", ["bark"] * self.BARKS),
        ("act", ["wag tail"]),
        ("say", "Okay, enough warming up. Here come the jokes!"),
    ] + [("joke", p) for p in self.JOKE_PROMPTS] + [
        ("say", "That's my time. You've been a great audience!"),
        ("act", ["wag tail"]),
    ]
```

`SAFE_JOKE_ACTIONS` limits the moves the model may choose during jokes, so it can never walk off stage or lie down mid-joke. `show_routine` is the script: **say** = speak, **act** = move, **joke** = ask the model.

### 5.2 Starting the show

```python
def think(self, text, disable_image=False):
    import re
    if re.search(self.SHOW_PATTERN, text or "", flags=re.I):
        self.last_heard = ""
        self.run_show()
        return ""
    return super().think(text, disable_image=disable_image)

def run_show(self):
    print("[show] starting the comedy show", flush=True)
    for kind, arg in self.show_routine():
        if not getattr(self, "running", True):
            break
        print(f"[show] {kind}: {arg if kind != 'act' else (arg[0], len(arg))}", flush=True)
        if kind == "say":
            self.show_say(arg)
        elif kind == "act":
            self.show_act(arg)
        elif kind == "joke":
            self.show_joke(arg)
        time.sleep(0.4)
    self.last_heard = ""
    self.after_say("")   # wait for moves, then sit and lights off
    print("[show] finished", flush=True)
```

`think` overrides the normal "send text to the model" step: a show phrase runs the show, and anything else goes to normal conversation. `run_show` steps through the script, logs each step, stops early on shutdown, and returns Buddy to rest at the end.

### 5.3 Speaking and moving

```python
def show_say(self, text):
    self.before_say(text)
    self.tts.say(text)

def show_act(self, actions):
    if all(a == "forward" for a in actions):
        for _ in actions:
            try:
                close, _d, _m = self.is_too_close()
            except Exception:
                close = False
            if close:
                print("[show] something is in the way, stopping the walk", flush=True)
                break
            self.action_flow.add_action("forward")
            self.action_flow.wait_actions_done()
    else:
        self.action_flow.add_action(*actions)
        self.action_flow.wait_actions_done()
```

Walking is done **one step at a time with an ultrasonic check before every step**, so Buddy stops instead of bumping into something. Other actions are queued and the program waits for them, keeping speech and movement in sequence.

### 5.4 Telling a joke with the language model

```python
def show_joke(self, prompt):
    import re
    self.action_flow.set_status(ActionStatus.THINK)
    try:
        result = super().think(prompt, disable_image=True)
    except Exception as e:
        print(f"[show] LLM problem: {e}", flush=True)
        return
    self.last_heard = ""
    parts = re.split(r"\bactions?\s*:", result.strip(), maxsplit=1, flags=re.I)
    text = re.sub(r"\*[^*]*\*", "", parts[0])
    text = re.sub(r"\s+", " ", text).strip()
    raw = parts[1] if len(parts) > 1 else ""
    acts = [a.strip().strip(".").lower().replace("_", " ") for a in re.split(r"[,\n]", raw)]
    acts = [a for a in acts if a in self.SAFE_JOKE_ACTIONS] or ["nod"]
    self.action_flow.add_action(*acts)
    if text:
        self.show_say(text)
    self.action_flow.wait_actions_done()
```

Buddy sends a joke prompt to the local model and splits the reply into speech and actions. Stage directions are removed, actions are filtered to the safe list (defaulting to a nod), and the gesture and joke happen together. If the model fails, the error is printed and the show continues. **Language in, generated language and physical action out.**

## 6. How the pieces fit together

A typed command goes to the program. If it is a show phrase, the scripted routine runs. Otherwise the language model writes a short reply and an action list. The program checks the action against keywords and a safe list, speaks the reply with Piper, and sends the action to the movement thread, which drives the servos. Every safety feature (the valid-action filter, the ultrasonic check, the safe joke list and the shutdown handler) exists so that a **small, unpredictable language model can control a physical robot safely**.
