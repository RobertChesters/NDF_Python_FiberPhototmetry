#   Created by Robert Chesters. Last modified 25.11.2025
#   Code to extract summation of time spent performing a certain behaviour
#   Works only if behavioural timestamps have already been created and saved as "stamps.csv"
#   A follow-up analysis after initial data processing in GUPPY

import os
import h5py
import numpy as np 
import pandas as pd 
import glob
import time

folder = r'C:\Users\chesters-r\Desktop\Week1'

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

def behaviour_mean_z(folder):
    os.chdir(folder)
    results_recording = pd.DataFrame()
    for recording in os.listdir(folder):
        if recording.startswith('week'):
            if os.path.isfile(recording + '/' + 'stamps.csv'):
                stamps = pd.read_csv(recording + '/' + 'stamps.csv')
                z_score = pd.DataFrame()
                path = glob.glob(os.path.join(recording,'*output*'))
                for i in list(path):
                    data = read_hdf5('z_score_m', i, 'data')
                    z_score[recording] = data.tolist()
                    for r, row in stamps.iterrows():
                        results_stamp = pd.DataFrame()
                        results_remainder = pd.DataFrame()
                        start = row['start']-10 #-10 because first 10 seconds of z_score is cut in Guppy processing
                        stop = row['stop']-10 #-10 because first 10 seconds of z_score is cut in Guppy processing
                        behaviour = row['behaviour']
                        temp = z_score.loc[start:stop]
                        results_stamp[behaviour] = temp.mean()
                        results_recording = pd.concat([results_recording, results_stamp], axis=0)
                        z_score = z_score.drop(temp.index)
                        results_remainder['otherActivity'] = z_score.mean() # other activity here is activity not attributed to eating or drinking
                    results_recording = pd.concat([results_recording, results_remainder], axis=0)
            else:
                continue
    results_recording.to_csv('results.csv')

start = time.time()
print("Started at: " + str(time.ctime()))    
print("")
behaviour_mean_z(folder)
end = time.time()
print("")
print("Finished at: " + str(time.ctime())) 
print("Elapsed time: " + str((end-start)/60) + " minutes.")
print("")