import pyautogui as pag
import pygetwindow as gw
import subprocess
import time 
import os
import difflib




locations = {
    "desktop" : os.path.join(os.path.expanduser("~"), "Onedrive","Desktop"),
    "downloads" : os.path.join(os.path.expanduser("~"), "Downloads"),
    "documents" : os.path.join(os.path.expanduser("~"), "Onedrive", "Documents"),
}

def open_file(name, location=None):
    if location:
        search_folders = [locations.get(location.lower(), locations["desktop"])]
    else:
        search_folders = list(locations.values())
    
    for folder in search_folders:
        all_files = os.listdir(folder)
        # lowercase everything for comparison
        matches = difflib.get_close_matches(
            name.lower(), 
            [f.lower() for f in all_files], 
            n=1, 
            cutoff=0.6
        )
        if matches:
            # find original filename to open
            actual = next(f for f in all_files if f.lower() == matches[0])
            os.startfile(os.path.join(folder, actual))
            return
    
    print(f"Couldn't find anything matching {name}")

def open_app(appName):
    appName = appName.lower()
    subprocess.Popen(f"start {appName}", shell=True)
    time.sleep(1.5)
    windows = gw.getWindowsWithTitle(appName)
    if not windows:
        time.sleep(1)
        windows = gw.getWindowsWithTitle(appName)
        if not windows:
            print(f"Couldn't find {appName}")
            return
    windows[0].activate()
    

def type_text(text):
    pag.write(text, interval = 0.05)

def press_key(key):
    pag.press(key)

def scroll(key):
    pag.click(960, 540)
    time.sleep(0.2)
    pag.scroll(key)

def execute_actions(actions):
    for action in actions:
        if action["action"] == "open app":
            open_app(action["name"])
        elif action["action"] == "type text":
            type_text(action["text"])
        elif action["action"] == "press key":
            press_key(action["key"])
        elif action["action"] == "scroll":
            time.sleep(3)
            if action["direction"].lower() == "up":
                scroll(30)
            else:
                scroll(-30)
        elif action["action"] == "open file":
            open_file(action["name"], action["location"])


