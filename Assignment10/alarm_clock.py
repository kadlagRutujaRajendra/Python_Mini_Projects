# https://www.fesliyanstudios.com/play-mp3/4383
import winsound
import time

CLEAR = "\033[23"
CLEAR_AND_RETURN = "\033[H"

def alarm(seconds):
    time_elapsed = 0
    print(CLEAR)
    
    
    while time_elapsed < seconds:
        time.sleep(1)
        time_elapsed += 1
        
        time_left = seconds - time_elapsed
        minutes_left = time_left // 60
        seconds_left = time_left % 60
        
        print(f"{CLEAR_AND_RETURN}Alarm will sound in: {minutes_left:02d} : {seconds_left:02d}")
    
    winsound.Beep(1000, 2000)  # 1000Hz for 2 seconds


minutes = int(input("How many minutes to wait: "))
seconds = int(input("How many seconds to wait: "))
total_seconds = minutes * 60 + seconds
alarm(total_seconds)