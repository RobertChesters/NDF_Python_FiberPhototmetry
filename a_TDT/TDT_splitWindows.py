#   Created by Robert Chesters. Last modified 19.12.2025
#   Code used to extract 5 minute (1800 second) recording periods from TDT streams that have been recorded as 5 minutes ON, 25 minutes OFF
#       20 hours (40/41 recording windows)
#   Edit the path to recordings to be processed at line 10 below

import os
import subprocess
import time

software_location = r"C:\TDT\Synapse"
path = r"C:\Users\chesters-r\Desktop\5"
output_dir = path + "\split"
folder = os.listdir(path)
os.chdir(path)
recordingWindow = list(range(0,13))
timeOn = list(range(0,73000, 1800))
timeOff = list(range(300, 73000, 1800))
def split_window():
    for f in folder:
        for i in recordingWindow:
            window = recordingWindow[i]
            on = timeOn[i]
            off = timeOff[i] 
            cmd = r"C:\TDT\Synapse\TankManager --load " + str(f) + " --keep " + str(on) + "-" + str(off) + " --save " + str(output_dir) + "/" + str(f) + "_" + str(window)
            subprocess.run(cmd)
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