# MCSoundBalancer

A Python script to balance the volume of Minecraft sounds by adjusting them in `sounds.json` if they exceed a set threshold.

## How to use

### Folders

- `sounds`: Folder with all the Minecraft sound files (the same folder you would find in a resource pack)

### Files

- `checkList.txt`: A list of paths (relative to the `sounds` folder) that need to be checked
- `base_sounds.json`: The original `sounds.json` file from the game (renamed)

### Variables

- `THRESHOLD`: Volume limit in decibels (default: `0.5`). Any sound louder than this will be lowered

## How it works

The script first reads `checkList.txt` and scans the `sounds` folder for audio files whose paths match any of the listed entries.

For each matching audio file, the script calculates its actual volume using `soundfile` and `numpy`. If the volume exceeds `THRESHOLD`, it computes a coefficient (`THRESHOLD / actual_volume`).

The script then generates a `sounds.json` file where each affected sound gets a `"volume"` field with the calculated coefficient. This file can be copied to `assets/minecraft/` in your resource pack.

A temporary file (`processed_files.txt`) is also created with full paths to all checked audio files — it can be safely deleted after the script finishes.