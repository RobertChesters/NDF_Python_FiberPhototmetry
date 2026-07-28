#   Created by Robert Chesters. Last modified 19.12.2025.
#   For splitting continuous video recordings in to 5 minute windows, during prolonged (20-hour) fiber photometry experiments
#   Edit mouse and recording session details in lines 9 and 10
#   Edit home directory at line 12

import os
import subprocess
import time

mouse = '271'
week = 'Week3_HFD'
home = r"C:\Users\chesters-r\Desktop\P705_FP_Fed-Fasted\mCherry"

path = home + "/" + week + "/" + mouse
output_dir = path + "\split"
folder = os.listdir(path)
os.chdir(path)
print(folder)
recordingWindow = list(range(0,39))
timeOn = list(range(0,70500, 1800))
timeOff = list(range(300, 70800, 1800))

def split_window():
    for f in folder:
        for i in recordingWindow:
            on = timeOn[i]
            off = timeOff[i] 
            cmd = r'C:\Users\chesters-r\Desktop\FFmpeg\bin\ffmpeg -i ' + str(f) + ' -ss ' + str(on) + ' -to ' + str(off) + ' -c copy ' + mouse + '_' + week + '_' + str(i) + '.avi' 
            subprocess.call(cmd, shell = True)
        print("Splitting complete for " +str(f))

start = time.time()
print("Started at: " + str(time.ctime()))        
split_window()
end = time.time()
print("")
print("All subjects complete")
print("Finished at: " + str(time.ctime())) 
print("Elapsed time: " + str((end-start)/60) + " minutes.")
print("")