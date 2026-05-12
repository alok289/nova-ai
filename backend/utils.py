import speech_recognition as sr
import pyttsx3
import time

# Initialize the text-to-speech engine with error handling for headless servers
try:
    engine = pyttsx3.init()
    HAS_SPEECH = True
except Exception as e:
    print(f"Speech Engine initialization failed (likely headless server): {e}")
    HAS_SPEECH = False

def speak(text):
    """Converts text to speech (No-op on headless servers)"""
    if not HAS_SPEECH:
        print(f"NOVA SPEAK (Muted): {text}")
        return
    try:
        engine.say(text)
        engine.runAndWait()
    except:
        pass

def listen(status_label_callback=None):
    """Listens for voice input and returns text (No-op on headless servers)"""
    if status_label_callback:
        status_label_callback("Status: Listening...")
    
    try:
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            # Adjust for ambient noise and listen
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            
            if status_label_callback:
                status_label_callback("Status: Processing...")
            
            command = recognizer.recognize_google(audio).lower()
            return command
    except Exception as e:
        print(f"Listen failed (likely no microphone): {e}")
        return "error: microphone not available on this system"

def listen_for_wake_word(wake_word="hey nova"):
    """
    Listens in the background for the specific wake word.
    Returns True if heard, False otherwise.
    """
    recognizer = sr.Recognizer()
    # Adjust sensitivity
    recognizer.energy_threshold = 300 
    with sr.Microphone() as source:
        # Reduced noise adjustment time for faster response
        recognizer.adjust_for_ambient_noise(source, duration=0.3)
        try:
            # Short listen for wake word
            audio = recognizer.listen(source, timeout=None, phrase_time_limit=2)
            text = recognizer.recognize_google(audio).lower()
            print(f"Heard: {text}") # Debug print to see what Nova hears
            if wake_word in text:
                return True
        except:
            pass
    return False
