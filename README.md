# Smart Mirror with AI Voice Assistant (Raspberry Pi 4)

A two-way-mirror display built on a **Raspberry Pi 4** running **MagicMirror²**, with a Python **voice assistant** that answers spoken questions through a large language model (Groq API) and replies through a speaker.

![Raspberry Pi](https://img.shields.io/badge/Raspberry_Pi_4-A22846?style=flat&logo=raspberrypi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Node.js](https://img.shields.io/badge/MagicMirror²-339933?style=flat&logo=nodedotjs&logoColor=white)

<p align="center">
  <img src="images/mirror.jpg" width="45%" alt="Finished smart mirror" />
  <img src="images/demo.jpg" width="45%" alt="Mirror in use" />
</p>

## How it works

```
                    ┌─ MagicMirror² (Node.js) ─ clock, calendar, weather, news on the display
Raspberry Pi 4 ─────┤
                    └─ assistant.py (Python) ─ microphone -> speech to text -> Groq LLM -> text to speech -> speaker
```

**Display (MagicMirror², [`magicmirror/config.js`](magicmirror/config.js))**

| Module | Position | Content |
|---|---|---|
| clock | top left | time and date (24 h) |
| calendar | top left | Indian public holidays (Google public calendar) |
| weather (2x) | top right | current weather and forecast (OpenWeather API key needed) |
| newsfeed | bottom bar | BBC News RSS |
| MMM-AssistantMk2 | bottom centre | assistant module |

**Voice assistant ([`assistant/assistant.py`](assistant/assistant.py))**

1. Listens on the microphone (noise-adjusted, up to 10 s per phrase).
2. Converts speech to text with Google speech recognition.
3. Sends the question, with the last few turns of the conversation, to a Groq-hosted LLM, asking for 1-2 line answers.
4. Speaks the answer with `pyttsx3` and prints it on the console.
5. Saying **"exit"** stops the assistant.

## Hardware

| Part | Purpose |
|---|---|
| Raspberry Pi 4 | runs MagicMirror² and the assistant |
| Monitor behind a two-way mirror | the display shows through the mirror |
| USB microphone | voice input |
| Speaker + amplifier | voice output |
| Power supply | Pi and display |

<p align="center">
  <img src="images/setup.png" width="45%" alt="Hardware setup" />
  <img src="images/setup2.jpg" width="45%" alt="Hardware setup, second view" />
</p>

## Setup

**1. MagicMirror²**: install it on Raspberry Pi OS (see the [MagicMirror² documentation](https://docs.magicmirror.builders/)), then copy [`magicmirror/config.js`](magicmirror/config.js) to `~/MagicMirror/config/config.js` and put your own OpenWeather API key and location in the two weather modules.

**2. Voice assistant**

```bash
cd assistant
pip install -r requirements.txt          # SpeechRecognition, pyttsx3, groq, PyAudio
export GROQ_API_KEY="your-key"           # from console.groq.com; never commit it
export GROQ_MODEL="a-current-groq-chat-model"   # see console.groq.com/docs/models
python assistant.py
```

> Groq retires models over time. The model used originally (`llama3-70b-8192`) was shut down in 2025, so the model is now set with `GROQ_MODEL` instead of being fixed in the code.

## Repository layout

```
assistant/assistant.py       voice assistant (speech -> LLM -> speech)
assistant/requirements.txt   Python packages
magicmirror/config.js        MagicMirror² configuration (API keys removed)
images/                      photos of the build and the finished mirror
```

## Possible extensions

Wake word instead of continuous listening, face recognition for per-user content, gesture control, smart-home control.

## License

[MIT](LICENSE) (c) 2026 Pawan Singh.
