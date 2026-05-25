import numpy as np
import matplotlib.pyplot as plt

def get_length(nparray, sampling_frequency):

    size = np.size(nparray)
    total_seconds = size/sampling_frequency

    time = np.linspace(0,total_seconds, size)

    return time



if __name__ == "__main__":
    filePath = '/home/harryc/d_bush/twave/hc_working/rawData/'
    file = 'Patient02_Channel1_EEG.npy'
    datapath = filePath + file

    posSWs = 'Patient02_Channel1_negSWs.npy'
    posSWPath = filePath + posSWs

    data = np.load(datapath)
    time = get_length = (data, 500)
    SWs = np.load(posSWPath)

    print(SWs)
    plt.plot(data[:8000], time[:8000])
    plt.show()

