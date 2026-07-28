#   Created by Robert Chesters. Last modified 20.11.2025
#   used to create a representative concatenated z-score trace. Used in Fiber Photometry Fed-Fasted experiment
#   amend line 12 to select a folder from which to create the representative graph

import os
import h5py
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt
import matplotlib.font_manager as font_manager
from scipy.interpolate import make_interp_spline as make_smooth

folder = r'C:\Users\chesters-r\Desktop\figures\week1_100_00\week1_100_00_output_1'
fontsize = 24
color = 'black'

#function for reading hdf5 files
def read_hdf5(event, filepath, key):
	if event:
		op = os.path.join(filepath, event+'.hdf5')
	else:
		op = filepath

	if os.path.exists(op):
		with h5py.File(op, 'r') as f:
			arr = np.asarray(f[key])
	else:
		#insertLog(f"{event}.hdf5 file does not exist", logging.ERROR)
		raise Exception('{}.hdf5 file does not exist'.format(event))
	return arr
	op = os.path.join(filepath, 'average')
	if not os.path.exists(op):
		os.mkdir(op)
	return op

#function for binning z-score data in to 1s bins, extracting an excel file of the data and plotting it
def z_score_graph(folder):
    os.chdir(folder)
    time = read_hdf5('timeCorrection_m', folder, 'timestampNew')
    data = read_hdf5('z_score_m', folder, 'data')
    ticks = list(range(0,12000,1160))
    tick_labels = ["12","14","16","18","20","22","0","2","4","6","8"]
    fig = plt.figure(figsize=(12,6), dpi=300)    
    ax = fig.add_subplot(111)
    ax.plot(time,data, color=color, linewidth=0.2)
    ax.set_ylabel('z-score', fontsize=fontsize)
    ax.set_xlabel('ZT (h)', fontsize=fontsize)
    ax.set_ylim(-4,8)
    ax.set_title('Concatenated z-score traces', fontsize=fontsize)
    ax.set_xticks(ticks)
    ax.set_xticklabels(tick_labels)
    ax.tick_params(axis='both', labelsize=fontsize)
    ax.spines['top'].set_visible(False)    # Hide the top spine
    ax.spines['right'].set_visible(False)  # Hide the right spine
    ax.spines['left'].set_visible(True)    # Show the left spine
    ax.spines['bottom'].set_visible(True)  # Show the bottom spine
    plt.savefig('concatenated_z-score.svg')
    plt.show()
    print('z-score graph complete')
            
z_score_graph(folder)

