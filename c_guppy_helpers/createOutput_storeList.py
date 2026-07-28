#   Created by Robert Chesters. Last modified 19.12.2025.
#   Used to copy the same storesList.csv to multiple folders when processing 20-hour (40/41 window) recordings of the same subject

import os
import shutil
import glob

home = r"C:\Users\chesters-r\Desktop"
path = r"C:\Users\chesters-r\Desktop\Week2\test"
folder = os.listdir(path)
def cp_storelist():
    for i in folder:
        src = home + "/" + "storesList.csv"
        dst = path + "/" + i + "/" + str(i) + '_' + 'output_1'
        shutil.copy(src, dst)
cp_storelist()
print("Complete\n")