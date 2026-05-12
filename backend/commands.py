import datetime
import webbrowser
import os
import psutil
import pyautogui
import screen_brightness_control as sbc
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from utils import speak
from memory import load_memory, save_memory, update_user_name
from security import is_authenticated, register_security

def handle_command(command, app):
    """
    Processes the voice command and executes the corresponding action.
    'app' is passed to update the GUI history.
    """
    
    if "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        response = f"The time is {current_time}"
        app.update_history(f"Nova: {response}")
        speak(response)

    elif "date" in command:
        today = datetime.date.today().strftime("%B %d, %Y")
        response = f"Today's date is {today}"
        app.update_history(f"Nova: {response}")
        speak(response)

    elif "name" in command:
        response = "My name is Nova, your personal assistant."
        app.update_history(f"Nova: {response}")
        speak(response)

    elif "youtube" in command:
        speak("Opening YouTube")
        url = "https://www.youtube.com"
        try:
            os.system(f"start {url}") # Force open on Windows
        except:
            webbrowser.open_new_tab(url)

    elif "chatbot" in command or "web dashboard" in command or "open web" in command:
        speak("Opening Nova Chatbot web interface")
        url = "http://localhost:8000/ui/index.html"
        try:
            os.system(f"start {url}")
        except:
            webbrowser.open_new_tab(url)

    elif "google" in command:
        search_query = command.replace("search google", "").replace("google", "").strip()
        if search_query:
            app.update_history(f"Nova: Searching Google for {search_query}...")
            speak(f"Searching Google for {search_query}")
            webbrowser.open(f"https://www.google.com/search?q={search_query}")
        else:
            app.update_history("Nova: What should I search for?")
            speak("What should I search for?")
            webbrowser.open("https://www.google.com")

    elif "chrome" in command:
        app.update_history("Nova: Opening Chrome...")
        speak("Opening Chrome")
        webbrowser.open("https://www.google.com")

    elif "calculator" in command:
        app.update_history("Nova: Opening Calculator...")
        speak("Opening Calculator")
        if os.name == 'nt':
            os.system('calc')
        else:
            app.update_history("Nova: Calculator command not supported on this OS.")

    elif "notepad" in command:
        app.update_history("Nova: Opening Notepad...")
        speak("Opening Notepad")
        if os.name == 'nt':
            os.system('notepad')
        else:
            app.update_history("Nova: Notepad is a Windows application.")

    elif "battery" in command:
        battery = psutil.sensors_battery()
        if battery:
            percentage = battery.percent
            response = f"The battery is at {percentage} percent."
            app.update_history(f"Nova: {response}")
            speak(response)
        else:
            app.update_history("Nova: Battery information not available.")
            speak("I couldn't find battery information.")

    elif "screenshot" in command:
        app.update_history("Nova: Taking screenshot in 3 seconds...")
        speak("Taking screenshot in 3 seconds")
        import time
        time.sleep(3)
        screenshot = pyautogui.screenshot()
        # Save in the project directory
        filename = f"screenshot_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        screenshot.save(filename)
        app.update_history(f"Nova: Screenshot saved as {filename}")
        speak("Screenshot taken")

    elif "weather" in command:
        app.update_history("Nova: Checking the weather update...")
        speak("Opening weather update for you")
        webbrowser.open("https://www.google.com/search?q=weather+update")

    elif "chat mode" in command:
        memory = load_memory()
        memory["chat_mode"] = True
        save_memory(memory)
        response = "Chat mode activated. I'm ready for a deep conversation!"
        app.update_history(f"Nova: {response}")
        speak(response)

    elif "exit chat mode" in command:
        memory = load_memory()
        memory["chat_mode"] = False
        save_memory(memory)
        response = "Exiting chat mode. I'm back to regular commands."
        app.update_history(f"Nova: {response}")
        speak(response)

    elif "my name is" in command:
        name = command.replace("my name is", "").strip()
        update_user_name(name)
        response = f"I'll remember that, {name}."
        app.update_history(f"Nova: {response}")
        speak(response)

    elif "what is my name" in command:
        name = load_memory()["user_name"]
        response = f"Your name is {name}."
        app.update_history(f"Nova: {response}")
        speak(response)

    elif "shutdown" in command:
        if is_authenticated(command):
            speak("Shutting down the system in 10 seconds.")
            os.system("shutdown /s /t 10")
        else:
            app.update_history("Nova: Security Alert! Unauthorized shutdown attempt.")
            speak("I cannot do that without your security phrase.")

    elif "restart" in command:
        if is_authenticated(command):
            speak("Restarting the system in 10 seconds.")
            os.system("shutdown /r /t 10")
        else:
            app.update_history("Nova: Security Alert! Unauthorized restart attempt.")
            speak("Access denied. Please use your security phrase.")

    elif "register security" in command:
        phrase = command.replace("register security", "").strip()
        if phrase:
            register_security(phrase)
            response = f"Security phrase set to: {phrase}. Use this for sensitive commands."
            app.update_history(f"Nova: {response}")
            speak(response)
        else:
            speak("What should be your security phrase?")

    elif "mute" in command:
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        volume = cast(interface, POINTER(IAudioEndpointVolume))
        volume.SetMute(1, None)
        app.update_history("Nova: System muted.")
        speak("System muted")

    elif "unmute" in command:
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        volume = cast(interface, POINTER(IAudioEndpointVolume))
        volume.SetMute(0, None)
        app.update_history("Nova: System unmuted.")
        speak("System unmuted")

    elif "brightness" in command:
        try:
            # Simple check for numbers in command
            import re
            numbers = re.findall(r'\d+', command)
            if numbers:
                level = int(numbers[0])
                sbc.set_brightness(level)
                response = f"Brightness set to {level} percent."
            else:
                sbc.set_brightness(50)
                response = "Brightness set to 50 percent."
            app.update_history(f"Nova: {response}")
            speak(response)
        except:
            app.update_history("Nova: Could not adjust brightness.")

    elif "exit" in command or "stop" in command:
        app.update_history("Nova: Goodbye!")
        speak("Goodbye")
        app.quit()

    else:
        # Check if chat mode is on or it's an unknown command
        memory = load_memory()
        if memory["chat_mode"] or "hey nova" in command:
            # Fallback to Gemini AI for conversational responses
            from chatbot import get_gemini_response
            app.update_history("Nova: Thinking...")
            response = get_gemini_response(command)
            app.update_history(f"Nova: {response}")
            speak(response)
        else:
            response = "I'm not sure how to help with that. Say 'chat mode' if you want to just talk!"
            app.update_history(f"Nova: {response}")
            speak(response)
