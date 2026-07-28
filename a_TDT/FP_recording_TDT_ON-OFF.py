import time
import tdt

print('30 minute habituation delay before first recording')
time.sleep(1800)
print('Starting first recording')
    
number_of_windows = list(range(0,41,1))
for i in number_of_windows:

    EXPERIMENT = 'FP4_Fed'
    TOTAL_TIME = 300
    
    # Connect to Synapse
    syn = tdt.SynapseAPI()
    # Set your experiment
    syn.setCurrentExperiment(EXPERIMENT)
    # Set the system to 'Record' mode
    syn.setModeStr('Record')
    # Wait five seconds to give 'getSystemStatus' time to update internally
    time.sleep(5)
    # Main Loop
    currTime = 0
    prevTime = 0
    
    # Poll the system status until it reaches the desired state
    while currTime < TOTAL_TIME:
        currTime = syn.getSystemStatus()['recordSecs']
        if prevTime != currTime:
            print(f'Current elapsed time: {currTime}s')
        prevTime = currTime

    # Our desired elapsed time has passed, switch to Idle mode
    syn.setModeStr('Idle')
    print(f'Recording complete for window: {i}')
    print(f'Waiting 25 minutes before starting next recording: {i+1}')
    time.sleep(1500)
    print(f'Starting next recording window: {i+1}')
    
print('All recordings complete')