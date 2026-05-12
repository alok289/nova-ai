import json
import os

MEMORY_FILE = "memory.json"

def load_memory():
    """Loads the memory from a JSON file"""
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, 'r') as f:
            return json.load(f)
    return {
        "user_name": "User",
        "favorite_apps": [],
        "routines": {},
        "chat_mode": False
    }

def save_memory(memory):
    """Saves the memory to a JSON file"""
    with open(MEMORY_FILE, 'w') as f:
        json.dump(memory, f, indent=4)

def update_user_name(name):
    memory = load_memory()
    memory["user_name"] = name
    save_memory(memory)

def get_user_name():
    return load_memory()["user_name"]
