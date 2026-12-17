import speech_recognition as sr
import pyttsx3
from groq import Groq
import os

# Groq API Client (key and model come from environment variables, never from the code)
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Groq retires models from time to time (llama3-70b-8192, used originally, was shut down
# in 2025). Pick a current chat model from https://console.groq.com/docs/models
MODEL = os.getenv("GROQ_MODEL")
if not MODEL:
    raise SystemExit("Set GROQ_MODEL to a current Groq chat model (see console.groq.com/docs/models)")

# Speech Recognition
recognizer = sr.Recognizer()
recognizer.energy_threshold = 300
recognizer.pause_threshold = 0.8

# Text To Speech
engine = pyttsx3.init()

# Conversation Memory
messages = [
    {
        "role": "system",
        "content": "Give short answers in 1-2 lines only."
    }
]


def speak(text):
    print("AI:", text)

    engine.say(text)
    engine.runAndWait()


def listen():
    with sr.Microphone() as source:
        try:
            print("Listening...")

            recognizer.adjust_for_ambient_noise(source)

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=10
            )

            text = recognizer.recognize_google(audio)

            print("You:", text)

            return text.lower()

        except Exception as e:
            print("Speech Error:", e)
            return ""


print("=" * 50)
print(" Smart AI Magic Mirror Assistant Started ")
print(" Say 'exit' to quit ")
print("=" * 50)

while True:

    query = listen()

    if not query:
        continue

    if "exit" in query:
        speak("Goodbye")
        break

    messages.append(
        {
            "role": "user",
            "content": query
        }
    )

    try:

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages
        )

        reply = response.choices[0].message.content

        print("\nAI:", reply)

        speak(reply)

        messages.append(
            {
                "role": "assistant",
                "content": reply
            }
        )

        # Limit chat history
        if len(messages) > 6:
            messages.pop(1)

    except Exception as e:
        print("API Error:", e)
