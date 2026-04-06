import soundfile as sf
import numpy as np
import os
import json
import time

sounds_folder = "sounds"
volumes_setup_file = "volumes setup.json"
folder_skip_list = "ignoreFolders.txt"
check_list = "checkFiles.txt"
debug = True

THRESHOLD = 0.6


if not os.path.exists(sounds_folder):
    os.makedirs(sounds_folder)
    print(f"Please, fill folder: {sounds_folder}")
    exit()
if not os.path.exists(folder_skip_list):
    with open(folder_skip_list, "w"): pass

def make_check_list():
    with open(folder_skip_list, "r") as file:
        skip_list = tuple(line.strip() for line in file.readlines())
    
    with open(check_list, "w") as file:
        for dirpath, _, filenames in os.walk(sounds_folder):
            if dirpath.startswith(skip_list): continue
            for filename in filenames:
                path = os.path.join(dirpath, filename)
                if path.endswith(".ogg"):
                    file.write(f"{path}\n")

def make_sounds_setup():
    volumes_list = []
    with open(check_list, "r") as file:
        sounds_list = [line.strip() for line in file.readlines()]
    for sound_path in sounds_list:
        data, _ = sf.read(sound_path)
        peak_amplitude = np.max(np.abs(data))
        if peak_amplitude > THRESHOLD:
            volume = round(THRESHOLD / peak_amplitude, 2)
            temp_dict = {"name": sound_path.removeprefix("sounds\\"), "volume": volume}
            volumes_list.append(temp_dict)
    with open(volumes_setup_file, "w") as file:
        file.write(json.dumps(volumes_list, indent=4).replace("\\\\", "\\/"))

if __name__ == "__main__":
    start = time.time()

    print(f"creating check list...") if debug else None
    make_check_list()
    print(f"setup sounds...") if debug else None
    make_sounds_setup()

    end = time.time()
    total = end - start
    if debug:
        print(f"{int(total // 3600)}h {int((total % 3600) // 60)}m {int(total % 60)}s {int((total - int(total)) * 1000)}ms")