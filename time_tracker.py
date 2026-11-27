from win32gui import GetForegroundWindow
import psutil
import time
import win32process

process_time={} #track total time application is active in the foreground
timestamp={} #dictionary to store latest Unix timestamp

while True:
    current_app = psutil.Process(win32process.GetWindowThreadProcessId(GetForegroundWindow())[1]).name().replace(".exe", "") #identifies the name of the active apps, removes the exe
    #TODO: find out how to multithread this because it only selects the CURRENT active window
    timestamp[current_app] = int(time.time()) #initialises the timestamp dictionary
    time.sleep(1) #pauses every 1 second
    if current_app not in process_time.keys():
        process_time[current_app] = 0 #if app is not in  process time, creates a new entry in the dictionary
    process_time[current_app] = process_time[current_app]+int(time.time())-timestamp[current_app]
    #takes existing active time + current timestamp - last recorded timestamp to get total duration app has been active
    print(process_time)