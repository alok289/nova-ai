import customtkinter as ctk
import threading
from PIL import Image, ImageTk
import time
import math
from utils import listen, speak, listen_for_wake_word
from commands import handle_command
import os

class NovaApp(ctk.CTk):
    def __init__(self, shared_history, engine):
        super().__init__()
        self.shared_history = shared_history
        self.engine = engine

        # Window Setup
        self.title("Nova AI Assistant")
        self.geometry("450x700")
        self.attributes("-topmost", True) # Keep the box on top
        ctk.set_appearance_mode("dark")
        
        # Main Layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Header
        self.header_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.header_frame.grid(row=0, column=0, pady=20, padx=20, sticky="ew")
        
        self.title_label = ctk.CTkLabel(self.header_frame, text="NOVA AI", font=("Orbitron", 32, "bold"), text_color="#00D2FF")
        self.title_label.pack()

        # History
        self.history_frame = ctk.CTkScrollableFrame(self, fg_color="#141414", corner_radius=15)
        self.history_frame.grid(row=1, column=0, pady=10, padx=20, sticky="nsew")
        
        # Footer
        self.footer_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.footer_frame.grid(row=2, column=0, pady=20, padx=20, sticky="ew")

        self.mic_label = ctk.CTkLabel(self.footer_frame, text="🎤", font=("Arial", 40), cursor="hand2")
        self.mic_label.pack()
        self.mic_label.bind("<Button-1>", lambda e: self.trigger_listen())
        
        self.status_label = ctk.CTkLabel(self.footer_frame, text="Status: Waiting for 'Hey Nova'...", font=("Inter", 13))
        self.status_label.pack(pady=5)

        # Sync Loop
        self.last_history_len = 0
        self.check_updates()

    def trigger_listen(self):
        """Triggers the engine to listen directly"""
        try:
            self.engine.start_listening_thread()
        except Exception as e:
            print(f"GUI Trigger Error: {e}")

    def check_updates(self):
        """Syncs GUI with global history and status"""
        # Update Status
        from main import global_status
        self.status_label.configure(text=global_status)
        
        if "Listening" in global_status:
            self.mic_label.configure(text_color="#00D2FF")
        else:
            self.mic_label.configure(text_color="white")

        # Update History
        if len(self.shared_history) > self.last_history_len:
            for i in range(self.last_history_len, len(self.shared_history)):
                msg = self.shared_history[i]
                self.add_message_card(msg["sender"], msg["text"])
            self.last_history_len = len(self.shared_history)
            
        self.after(500, self.check_updates)

    def add_message_card(self, sender, message):
        card_color = "#1E1E1E" if sender == "Nova" else "#2A2A2A"
        text_color = "#00D2FF" if sender == "Nova" else "#FFFFFF"
        
        card = ctk.CTkFrame(self.history_frame, fg_color=card_color, corner_radius=10)
        card.pack(pady=5, padx=10, fill="x")
        
        label_sender = ctk.CTkLabel(card, text=sender, font=("Inter", 11, "bold"), text_color=text_color)
        label_sender.pack(anchor="w", padx=10, pady=(5, 0))
        
        label_msg = ctk.CTkLabel(card, text=message, font=("Inter", 13), wraplength=350, justify="left")
        label_msg.pack(anchor="w", padx=10, pady=(0, 5))
        
        # Scroll to bottom
        self.history_frame._parent_canvas.yview_moveto(1.0)

if __name__ == "__main__":
    # This is handled by main.py now
    pass
