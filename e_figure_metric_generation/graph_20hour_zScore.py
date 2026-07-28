#   Created by Robert Chesters. Last modified 24.11.2025.
#   This code will process anad analyse data from 1 week / recording session (e.g. Week 1 Fed state)
#   Amend home directory in line 13 to location of your data
#   Amend recording lables at lines 15-17 and sensor label at line 18 to fit your experiment

import os
import h5py
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt
import matplotlib.font_manager as font_manager
from scipy.interpolate import make_interp_spline as make_smooth

home = r'L:\!NDF\_RobChesters\ElectronicLabBook_andDATA\TVA_2347-20-2021_FiberPhotometry\ANALYSIS\FullTrace'
week1 = 'week1_fed'
week2 = 'week2_fasted'
week3 = 'week3_hfd'
sensor = 'GCaMP'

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
		raise Exception('{}.hdf5 file does not exist'.format(event))
	return arr

#function for creating avergae folder
def makeAverageDir(filepath):
	op = os.path.join(filepath, 'average')
	if not os.path.exists(op):
		os.mkdir(op)
	return op

#function for binning z-score data in to 1s bins, extracting an excel file of the data and plotting it
def z_score_binning(folder, week, sensor):
    os.chdir(folder)
    z_score_all = pd.DataFrame()
    for subject in os.listdir(folder):
        if not (subject.startswith('.') or subject.startswith('average')):
            path = folder + '/' + subject
            print(path)
            z_score = pd.DataFrame()
            time = read_hdf5('timeCorrection_m', path, 'timestampNew')
            data = read_hdf5('z_score_m', path, 'data')
            z_score['timestamp'] = time.tolist()
            z_score['data'] = data.tolist()
            z_score_bin = z_score.groupby(z_score['timestamp'].apply(lambda i: 1*round(i/1)))['data'].mean().reset_index()
            z_score_bin.to_csv(path + '/' + str(subject) + '_z-score_bin.csv', index = False)
            y = z_score_bin.loc[:, 'data']
            x = range(1,(len(list(y)))+1,1)
            fig = plt.figure()  
            ax = fig.add_subplot(111)
            ax.plot(x,y, color= 'black')
            ax.set_title('z_score (1sec bins)')
            ax.set_ylabel('z-score')
            ax.set_xlabel('Time(seconds)')
            ax.set_ylim(-5,10)
            fig.suptitle(str(subject))
            plt.savefig(path + '/' + str(subject) + '.png')
            plt.savefig(path + '/' + str(subject) + '.svg')
            plt.show()
            print('z-score binning complete for ' + str(subject))
            df = pd.DataFrame(y).reset_index()
            z_score_all = pd.concat([z_score_all, df['data']], axis = 1)
            z_score_all = z_score_all.rename(columns = {'data': str(subject)})
            print('Data added to z-score_all')
    #z_score_all = z_score_all.reset_index()                  
    z_score_all.to_csv(home + '/' + sensor + '/' + week + '_z_score_all.csv', index = False)    
    print('Function: z-score binning finished.')

#function for creating an average z-score of a group
def calculate_mean_z_score(folder, week):
    os.chdir(folder)
    z_score_all = pd.read_csv(week + '_z_score_all.csv')
    mean_z_score = pd.DataFrame()
    mean_z_score['data'] = z_score_all.mean(axis = 1)
    mean_z_score.to_csv(week + '_z_score_mean.csv', index = False)
    SD_z_score = pd.DataFrame()
    SD_z_score['data'] = z_score_all.std(axis = 1)
    SD_z_score.to_csv(week + '_z_score_SD.csv', index = False)
    y = mean_z_score['data'].loc[0:11310]
    x = range(1,(len(list(y)))+1,1)
    x = pd.DataFrame()
    x['seconds'] = list(range(1,(len(list(y))+1),1))
    x = x['seconds']
    x_y_spline = make_smooth(x, y)
    x_ = np.linspace(x.min(), x.max(), 290)
    y_ = x_y_spline(x_)
    ticks = list(range(0,12000,2320))
    tick_labels = list((range(0,21,4)))
    fig = plt.figure()  
    ax = fig.add_subplot(111)
    ax.plot(x_,y_, color= 'black', linewidth = 1)
    ax.set_title('Mean z-score: ' + week)
    ax.set_ylabel('z-score')
    ax.set_xlabel('Hours of recording')
    ax.set_ylim(-2,2)
    ax.set_xlim(0, 12000)
    ax.set_xticks(ticks)
    ax.set_xticklabels(tick_labels)
    ax.axvspan(290, 7250, alpha=0.25, color='black')
    ax.axvline(9280, alpha=0.75, color='red', ls='--')
    plt.savefig(week + 'mean_z-score.png')
    plt.savefig(week + 'mean_z-score.svg')
    plt.show()
    print('Function: calculate_mean_z_score finished.')

def group_graphs(folder):
    fed = pd.read_csv('week1_fed_z_score_mean.csv')
    fasted = pd.read_csv('week2_fasted_z_score_mean.csv')
    hfd = pd.read_csv('week3_hfd_z_score_mean.csv')
    y1 = fed['data'].loc[0:11310]
    y2 = fasted['data'].loc[0:11310]
    y3 = hfd['data'].loc[0:11310]
    x = pd.DataFrame()
    x['seconds'] = list(range(1,(len(list(y1))+1),1))
    x = x['seconds']
    x_y1_spline = make_smooth(x, y1)
    x_ = np.linspace(x.min(), x.max(), 290)
    y1_ = x_y1_spline(x_)
    x_y2_spline = make_smooth(x, y2)
    x_ = np.linspace(x.min(), x.max(), 290)
    y2_ = x_y2_spline(x_)
    x_y3_spline = make_smooth(x, y3)
    x_ = np.linspace(x.min(), x.max(), 290)
    y3_ = x_y3_spline(x_)
    ticks = list(range(0,12000,2320))
    tick_labels = list((range(0,21,4)))
    fig = plt.figure()
    ax1 = fig.add_subplot(111)
    ax1.plot(x_,y1_, color= 'green', linewidth = 1)
    ax1.set_title('Mean z-score')
    ax1.set_ylabel('z-score')
    ax1.set_xlabel('Hours of recording')
    ax1.set_ylim(-2,2)
    ax1.set_xlim(0,12000)
    ax2 = fig.add_subplot(111)
    ax2.plot(x_,y2_, color= 'black', linewidth = 1)
    ax2.set_ylabel('z-score')
    ax2.set_xlabel('Hours of recording')
    ax2.set_ylim(-2,2)
    ax3 = fig.add_subplot(111)
    ax3.plot(x_,y3_, color= 'magenta', linewidth = 1)
    ax3.set_ylabel('z-score')
    ax3.set_xlabel('Hours of recording')
    ax3.set_ylim(-2,2)
    ax3.set_xticks(ticks)
    ax3.set_xticklabels(tick_labels)
    ax3.axvspan(290, 7250, alpha=0.25, color='black')
    ax3.axvline(9280, alpha=0.75, color='red', ls='--')
    plt.legend(['Fed', 'Fasted', 'HFD'])
    plt.savefig('allGroups.png')
    plt.savefig('allGroups.svg')
    plt.show()

makeAverageDir(home)
z_score_binning(home + '/' + sensor + '/' + week3, week3, sensor)
calculate_mean_z_score(home + '/' + sensor, week1)
group_graphs(home + '/' + sensor)