import soundfile as sf
import numpy as np
import os
import json
import time

sounds_folder = "sounds"
sounds_setup_file = "sounds.json"
base_sounds_setup_file = "base_sounds.json"
check_list_file = "checkList.txt"
check_full_list_file = "checkFullList.txt"
debug = False

THRESHOLD = 0.5


if not os.path.exists(sounds_folder):
    os.makedirs(sounds_folder)
    print(f"Please, fill folder: {sounds_folder}")
    exit()
if not os.path.exists(check_list_file):
    with open(check_list_file, "w"): pass

def make_check_full_list():
    with open(check_list_file, "r") as file:
        check_list = tuple(line.strip() for line in file.readlines())
    
    with open(check_full_list_file, "w") as file:
        for dirpath, _, filenames in os.walk(sounds_folder):
            for filename in filenames:
                path = os.path.join(dirpath, filename)
                if path.startswith(check_list) and path.endswith(".ogg"):
                    print(f"Added {path} to check full list")
                    file.write(f"{path}\n")



def get_name_sound_event(json_data: dict, target_name_sound: str):
    results = []
    for event, sounds in json_data.items():
        
        if not isinstance(sounds, dict):
            continue

        sounds_list = sounds.get("sounds")
        if not isinstance(sounds, dict):
            continue

        for sound in sounds_list:
            if isinstance(sound, str) and sound == target_name_sound:
                results.append(event)
                break
            elif isinstance(sound, dict) and sound.get("name") == target_name_sound:
                results.append(event)
                break
    
    return results

def add_data_to_setup(base_sounds_data: dict, setup_dict: dict, sound_events_list: list, name: str, volume: float):
    for event in sound_events_list:
        if event not in setup_dict.keys():
            setup_dict[event] = {"sounds": []}
            subtitle = base_sounds_data.get("subtitle")
            if subtitle:
                setup_dict[event]["subtitle"] = subtitle

        sounds_data = base_sounds_data[event]["sounds"]
        if not isinstance(sounds_data, list):
            continue
        
        for sound in sounds_data:
            if sound == name:
                setup_dict[event]["sounds"].append({"name": name, "volume": volume})
            elif isinstance(sound, dict) and sound.get("name") == name and sound.get(volume, 1) > volume:
                temp_dict = sound.copy()
                temp_dict.update({"name": name, "volume": volume})
                setup_dict[event]["sounds"].append(temp_dict)
                


def make_sounds_setup(base_sounds_data: dict):
    setup_dict = {}
    with open(check_full_list_file, "r") as file:
        sounds_list = [line.strip() for line in file.readlines()]

    for sound_path in sounds_list:
        data, _ = sf.read(sound_path)
        peak_amplitude = np.max(np.abs(data))
        if peak_amplitude > THRESHOLD:
            name = sound_path.removeprefix("sounds\\").removesuffix(".ogg").replace("\\", "/")
            print(f"Checking {name}...") if debug else None
            sound_events_list =  get_name_sound_event(base_sounds_data, name)
            volume = np.round(THRESHOLD / peak_amplitude, 2).item()
            add_data_to_setup(base_sounds_data, setup_dict, sound_events_list, name, volume)

    with open(sounds_setup_file, "w") as file:
        json.dump(setup_dict, file, indent=4)
    
if __name__ == "__main__":
    start = time.time()

    print(f"creating check full list...") if debug else None
    make_check_full_list()
    print(f"setup sounds...") if debug else None
    with open(base_sounds_setup_file, "r") as file:
        data = json.load(file)
    make_sounds_setup(data)
    print("Setups complete.")

    end = time.time()
    total = end - start
    if debug:
        print(f"Total time: {int(total // 3600)}h {int((total % 3600) // 60)}m {int(total % 60)}s {int((total - int(total)) * 1000)}ms")