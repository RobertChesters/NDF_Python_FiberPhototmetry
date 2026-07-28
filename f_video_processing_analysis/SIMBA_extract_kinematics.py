#   Created by Robert Chesters. Last modified 11.06.2025.
#   Used to extract movement data from coordinates obtained using SIMBA (https://github.com/sgoldenlab/simba)

import os
import pandas as pd
import numpy as np
import time

path = r'D:\TT_Setmelanotide\SIMBA\project_folder\csv\features_extracted'
os.chdir(path)
pixel_distance = 0.75  # in pixels
start_time = time.time()  
canMove_all = pd.DataFrame()

for csv_file in os.listdir(path):
    print(f"Loading coordinates for: {csv_file}")
    data = pd.read_csv(csv_file)
    mask = (data['torsomid_p'] < 0.6)
    data.loc[mask, ['torsomid_x', 'torsomid_y']] = None, None
    x_coords = data['torsomid_x'].fillna(method='ffill').to_numpy()
    y_coords = data['torsomid_y'].fillna(method='ffill').to_numpy()
    valid_mask = ~np.isnan(x_coords) & ~np.isnan(y_coords)
    x_coords = x_coords[valid_mask]
    y_coords = y_coords[valid_mask]
    dx = np.diff(x_coords)
    dy = np.diff(y_coords)
    distances = np.sqrt(dx**2 + dy**2) / pixel_distance
    canMove_all[csv_file] = pd.Series(distances)

canMove_all.to_csv('torsomidMovement_ALL.csv', index=False)
end_time = time.time()  # End the timer
print("Execution time: ", end_time - start_time, "seconds")  # Print the execution time