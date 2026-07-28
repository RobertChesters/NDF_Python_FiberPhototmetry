#   Created by Robert Chesters. Last modified on 05.11.2024
#   This script generates an animated video plot of a fiberphotometry recording

import os
import h5py
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, writers
from itertools import count

folder = r'C:\Users\chesters-r\Desktop\TEST'
subject = 'test'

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

#function for binning z-score data in to 1s bins, extracting an excel file of the data and plotting it
def z_score_binning(folder):
    os.chdir(folder)
    path = folder
    print(path)
    z_score = pd.DataFrame()
    time = read_hdf5('timeCorrection_m', path, 'timestampNew')
    data = read_hdf5('z_score_m', path, 'data')
    z_score['timestamp'] = time.tolist()
    z_score['data'] = data.tolist()    
    z_score_bin = z_score.groupby(z_score['timestamp'].apply(lambda i: 1*round(i/1)))['data'].mean().reset_index()
    z_score_bin.to_csv(path + '/' + str(subject) + '_z-score_bin.csv', index = False)

def create_animation(folder):
    os.chdir(folder)
    path = folder
    print(path)
    df = pd.read_csv(path + '/' + str(subject) + '_z-score_bin.csv')
    x= []
    y= []
    fig, ax = plt.subplots()
    plt.figure(dpi=300, figsize=(10,5))
    ax.set_xlim(0, 300)
    ax.set_ylim(-3, 5)
    line, = ax.plot(x,y, color = 'green', linewidth=2)
    ax.set_title('z_score (1sec bins)')
    ax.set_ylabel('Z Score', fontsize=12)
    ax.set_xlabel('Time (seconds)', fontsize=12)
    ax.tick_params(axis='both', which='major', labelsize=12)
    counter = count(0,1)
             
    def update(i):
        idx = next(counter)
        x.append(df.iloc[idx,0])
        y.append(df.iloc[idx,1])
        line.set_xdata(x)
        line.set_ydata(y)
        return line
    ani = FuncAnimation(fig=fig,func=update,frames=290, interval=1)
    Writer = writers['ffmpeg']
    writer = Writer(fps=1, bitrate=1800)
    ani.save('_z-score_ani.mp4', writer)
    plt.show()
    print('Done' + str(subject))

z_score_binning(folder)
create_animation(folder)