import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import stft

def get_length(nparray, sampling_frequency):

    size = np.size(nparray)
    total_seconds = size/sampling_frequency

    time = np.linspace(0,total_seconds, size)

    return time

def return_events(data_trimmed, nparray, sampling_frequency):

    timeInSeconds = np.size(data_trimmed)/sampling_frequency

    event_times_trimmed = nparray[nparray[:,0]<timeInSeconds]    
    event_times = event_times_trimmed[:,0]

    indices = np.searchsorted(time, event_times)

    event_values = data_trimmed[indices]

    return event_times, event_values

def power_log_spectra(data, fs):

    data = np.squeeze(data)
    # FFT
    n = len(data)
    freqs = np.fft.rfftfreq(n, d=1/fs)
    fft_vals = np.fft.rfft(data)

    # Power spectrum
    power = np.abs(fft_vals) ** 2

    # Log power (dB)
    power_db = 10 * np.log10(power + 1e-12)  # avoid log(0)

    plt.plot(freqs, power_db)
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Power (dB)")
    plt.title("Log Power Spectrum (FFT)")
    plt.show()




if __name__ == "__main__":

    fs = 500
   
    filePath = './rawData/'
    file = 'Patient02_Channel1_EEG.npy'
    datapath = filePath + file

    posSWs = 'Patient02_Channel1_posSWs.npy'
    posSWPath = filePath + posSWs

    negSWs = 'Patient02_Channel1_negSWs.npy'
    negSWPath = filePath + negSWs

    data = np.load(datapath)
    data_trimmed = data[0:32000]

    time = get_length(data_trimmed, fs)

    posSW = np.load(posSWPath)
    negSW = np.load(negSWPath)


    print(negSW.shape)
    posSW_times, posSW_values = return_events(data_trimmed, posSW, fs)

    print(negSW.shape)
    negSW_times, negSW_values = return_events(data_trimmed, negSW, fs)

    fig, axes = plt.subplots(2, 1)  # 2 rows, 1 column
    
    axes[0].plot(time,data_trimmed)
    axes[0].scatter(posSW_times, posSW_values, color='red', s=80, label='posSW Event')
    axes[0].scatter(negSW_times, negSW_values, color ='green', s=80, label='negSW Event')
    axes[0].set_xlabel('Time [sec]')
    axes[0].set_ylabel('Abstracted Voltage Levels')
    axes[0].set_title('Time series of EEG')
    axes[0].legend()

    f, t, Zxx = stft(data_trimmed[:,0], fs=fs, nperseg=256)

    axes[1].pcolormesh(t, f, np.abs(Zxx), shading='gouraud')
    axes[1].set_ylabel('Frequency [Hz]')
    axes[1].set_ylim(0,8)
    axes[1].set_xlabel('Time [sec]')
    axes[1].set_title('STFT (Spectrogram)')

    plt.tight_layout()
    plt.show()

