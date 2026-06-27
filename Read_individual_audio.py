import wave
import matplotlib.pyplot as plt
import numpy as np
from scipy.fft import fft
import librosa
import os


DIR = 'keystorke/singal'
FILE_NAME = input("请输入文件名：")
THRESHOLD = 0.25
UPPER_BOUND = 10000
LOWER_BOUND = 18000
IMAGE_PATH = os.path.join('image', FILE_NAME.split('.')[0] + '.png')


f = wave.open(os.path.join(DIR, FILE_NAME), "rb")
parameters = f.getparams()
print(parameters)
nchannels, sampwidth, framerate, nframes = parameters[:4]
print(nchannels, sampwidth, framerate, nframes)
str_byte_data = f.readframes(nframes)
wave_data = np.frombuffer(str_byte_data, dtype=np.int16)
wave_data_normalization = wave_data*1.0/(max(abs(wave_data)))
time = np.arange(0, wave_data_normalization.shape[0])

plt.suptitle(FILE_NAME)
#时域图
plt.subplot(2, 2, 1)
plt.title('data')
plt.plot(time, wave_data_normalization, color='blue')
#频域图
plt.subplot(2, 2, 3)
fft_wave_data = fft(wave_data)
print(fft_wave_data)
plt.title('fft')
plt.plot(abs(fft_wave_data), color='red')
#mfcc
plt.subplot(1, 2, 2)
mfccs = librosa.feature.mfcc(y=wave_data.astype('float'), sr=framerate, n_mfcc=13)
librosa.display.specshow(mfccs, x_axis='time', cmap='viridis')
plt.colorbar()
plt.title('MFCC')
plt.tight_layout()

plt.subplots_adjust(hspace=0.5,wspace=0.05)
plt.savefig(IMAGE_PATH)
plt.show()