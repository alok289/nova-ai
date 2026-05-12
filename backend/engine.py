import threading
import time
from utils import listen, speak, listen_for_wake_word
from commands import handle_command

class NovaEngine:
    def __init__(self, message_callback=None, status_callback=None):
        self.is_listening = False
        self.is_waiting_for_wake_word = True
        self.message_callback = message_callback # To send messages to the UI (Web or CLI)
        self.status_callback = status_callback # To update status
        self.running = False

    def start(self):
        self.running = True
        self.start_wake_word_thread()

    def stop(self):
        self.running = False

    def update_history(self, message):
        if self.message_callback:
            self.message_callback(message)

    def set_status(self, status):
        if self.status_callback:
            self.status_callback(status)
        # Terminal is now cleaned up via main.py dashboard

    def start_wake_word_thread(self):
        thread = threading.Thread(target=self.wake_word_loop)
        thread.daemon = True
        thread.start()

    def wake_word_loop(self):
        while self.running:
            if self.is_waiting_for_wake_word and not self.is_listening:
                self.set_status("Status: Waiting for 'Hey Nova'...")
                if listen_for_wake_word("hey nova"):
                    self.update_history("Nova: Yes? I'm listening...")
                    speak("Yes?")
                    self.start_listening_thread()
            time.sleep(0.5)

    def start_listening_thread(self):
        if self.is_listening:
            return
        self.is_waiting_for_wake_word = False
        self.set_status("Status: Listening...")
        thread = threading.Thread(target=self.process_voice_input)
        thread.daemon = True
        thread.start()

    def process_voice_input(self):
        command = listen(status_label_callback=self.set_status)
        if command.startswith("error:"):
            if "could not understand" not in command:
                 self.update_history(f"Nova: {command.replace('error: ', '')}")
        else:
            self.set_status("Status: Processing...")
            self.update_history(f"You: {command}")
            handle_command(command, self)
        
        self.set_status("Status: Waiting for 'Hey Nova'...")
        self.is_waiting_for_wake_word = True

    def quit(self):
        self.stop()
