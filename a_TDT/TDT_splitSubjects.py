#   Created by Robert Chesters. Last modified 19.12.2025
#   code used to split two subjects recorded at the same time using TDT synapse software.
#   Subject A is usually the subject on the left when recording, C is usually the subject on the right
#   Edit the path containing recordings to be split before executing the script below (line 10)

import os
import subprocess
import time

software_location = r"C:\TDT\Synapse"
path = r"C:\Users\chesters-r\Desktop\split"
output_dir = path + "\split"
folder = os.listdir(path)
os.chdir(path)
def split_subjects():
    for i in folder:
        cmd_A = r"C:\TDT\Synapse\TankManager.exe --load " + str(i) + " --include 405A,465A --save " + str(output_dir) + "/A_" +str(i)
        cmd_C = r"C:\TDT\Synapse\TankManager.exe --load " + str(i) + " --include 405C,465C --save " + str(output_dir) + "/C_" +str(i)
        subprocess.run(cmd_A)
        subprocess.run(cmd_C)
start = time.time()
print("Started at: " + str(time.ctime()))     
split_subjects()
end = time.time()
print("")
print("All subjects complete")
print("Finished at: " + str(time.ctime())) 
print("Elapsed time: " + str((end-start)/60) + " minutes.")