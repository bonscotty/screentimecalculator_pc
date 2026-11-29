from win32gui import GetForegroundWindow
import psutil
import time
import win32process

def timeTracker(dict_process_time, dict_timestamp):
        current_app = psutil.Process(win32process.GetWindowThreadProcessId(GetForegroundWindow())[1]).name().replace(".exe", "") #identifies the name of the active apps, removes the exe
        #TODO: find out how to multithread this because it only selects the CURRENT active window
        dict_timestamp[current_app] = int(time.time()) #initialises the timestamp dictionary
        time.sleep(1) #pauses every 1 second
        if current_app not in dict_process_time.keys():
            dict_process_time[current_app] = 0 #if app is not in  process time, creates a new entry in the dictionary
        dict_process_time[current_app] = dict_process_time[current_app]+int(time.time())-dict_timestamp[current_app]
        #takes existing active time + current timestamp - last recorded timestamp to get total duration app has been active
        print(dict_process_time) 

def main():
    process_time={} #track total time application is active in the foreground
    timestamp={} #dictionary to store latest Unix timestamp
    
    print("Method start")
    try: 
        while True:
            timeTracker(process_time, timestamp)
    except  KeyboardInterrupt:
         print("Process interrupted by keyboard")
    
    
if __name__ == "__main__":
    main()