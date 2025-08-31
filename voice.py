import queue
import sounddevice as sd
from vosk import Model, KaldiRecognizer
import json
import pyttsx3
import datetime
#Initialize the Vosk model and TTS engine
model = Model("model")
recognizer = KaldiRecognizer(model, 16000)
audio_queue = queue.Queue()
tts_engine = pyttsx3.init()
#Callcback function to process audio input
def callback (indata, frames, time, status):
    if status:
        print(status)
    audio_queue.put(bytes(indata))
#Function to process user input and generate responses
def process_query(query):
    query = query.lower()
    if "time" in query:
        now= datetime.datetime.now().strftime("%H:%M")
        response = f"The current time is {now}"
    elif "date" in query:
        today = datetime.datetime.now().strftime("%B %d, %Y")
        response = f"Today's date is {today}"
    else:
        response= "I'm sorry, I didn't understand that."
    return response
#Open the audio stream and start processing
with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                       channels=1, callback=callback):
    print("Listening...")
    while True:
        data = audio_queue.get()
        if recognizer.AcceptWaveform(data):
            result = recognizer.Result()
            text = json.loads(result).get("text", "")
            if text:
                print(f"You said: {text}")
                response = process_query(text)
                print(f"Assistant: {response}")
                tts_engine.say(response)
                tts_engine.runAndWait()
# Continuously listen for audio input
# The loop will keep running, processing audio input and generating responses
# until the program is manually stopped.
