import os
import json

MEMORY_FILE = "cli_res_sensor_memory.json"


def load_sensor_memory():
    """Loads the previous week's sensor status from your hard drive."""
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, 'r') as f:
            return json.load(f)
    return {}


def save_sensor_memory(memory_dict):
    """Saves the current status to the hard drive for next time."""
    with open(MEMORY_FILE, 'w') as f:
        json.dump(memory_dict, f)
