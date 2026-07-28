#   Created by Robert Chesters. Last modified 19.12.2025.
#   Code reduces the frames per second (fps) of a given video to 1fps
#   Edit path containing videos at line 9

import os
import subprocess
import time

path = r"C:\Users\chesters-r\Desktop\test"
folder = os.listdir(path)
os.chdir(path)
print(folder)
def reduce_frames():
    for f in folder:
        cmd = r'C:\ffmpeg\bin\ffmpeg -i ' + str(f) + ' -filter:v fps=1 ' + str(f) + '_fps-1.avi' 
        subprocess.call(cmd, shell = True)
        print(cmd)
start = time.time()
print("Started at: " + str(time.ctime()))
reduce_frames()
end = time.time()
print("")
print("All subjects complete")
print("Finished at: " + str(time.ctime())) 
print("Elapsed time: " + str((end-start)/60) + " minutes.")
print("")
