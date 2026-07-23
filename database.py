# PermitPilot - Data & Calculations Module
# Author: Adityan Vinodhan

import os

# Text file where driving sessions are stored
FILE_NAME = "drives.txt"


# Reads all saved drives from the text file
def load_drives():
    drives = []
    if not os.path.exists(FILE_NAME):
        return drives

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                cleaned_line = line.strip()
                if cleaned_line:
                    drives.append(cleaned_line.split("|"))
    except Exception:
        pass

    return drives


# Appends a single new drive session to the file
def save_drive(date, hours, night_hours, vehicle, notes):
    clean_vehicle = vehicle.strip() if vehicle else ""
    clean_notes = notes.strip() if notes else ""
    formatted_drive = f"{date}|{hours}|{night_hours}|{clean_vehicle}|{clean_notes}\n"

    with open(FILE_NAME, "a") as file:
        file.write(formatted_drive)


# Overwrites the text file when a drive is edited or deleted
def save_all_drives(drives):
    with open(FILE_NAME, "w") as file:
        for drive in drives:
            vehicle = drive[3].strip() if len(drive) > 3 and drive[3] else ""
            notes = drive[4].strip() if len(drive) > 4 and drive[4] else ""
            formatted_drive = f"{drive[0]}|{drive[1]}|{drive[2]}|{vehicle}|{notes}\n"
            file.write(formatted_drive)


# Adds up all total driving hours
def calculate_total_hours(drives):
    total_hours = 0.0
    for drive in drives:
        try:
            total_hours += float(drive[1])
        except (ValueError, IndexError):
            continue
    return round(total_hours, 1)


# Adds up all night driving hours
def calculate_night_hours(drives):
    night_hours = 0.0
    for drive in drives:
        try:
            night_hours += float(drive[2])
        except (ValueError, IndexError):
            continue
    return round(night_hours, 1)
