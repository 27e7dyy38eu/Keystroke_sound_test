import librosa
import matplotlib.pyplot as plt
from scipy.fft import fft

INPUT_FILE1 = r"keystorke/before/r.wav"
INPUT_FILE2 = r"keystorke/before/d.wav"
INPUT_FILE3 = r"keystorke/before/x.wav"

RMS_THRESHOLD = 0.0075
RMS_UPPER_BOUND = 4
RMS_LOWER_BOUND = 20
FRAME_LENGTH = 8192*2
HOP_LENGTH = int(FRAME_LENGTH * 0.5)

#计算 RMS
waveform_1, sr_1 = librosa.load(INPUT_FILE1, sr=None)
waveform_2, sr_2 = librosa.load(INPUT_FILE2, sr=None)
waveform_3, sr_3 = librosa.load(INPUT_FILE3, sr=None)


fft_1 = fft(waveform_1)
fft_2 = fft(waveform_2)
fft_3 = fft(waveform_3)


plt.subplot(4,1,1)
plt.title('fft_1')
plt.plot(abs(fft_1), color='red')

plt.subplot(4,1,2)
plt.title('fft_2')
plt.plot(abs(fft_2), color='green')

plt.subplot(4,1,3)
plt.title('fft_3')
plt.plot(abs(fft_3), color='blue')

plt.subplot(4,1,4)
plt.title('fft_1+fft_2+fft_3')
plt.plot(abs(fft_1), color='red')
plt.plot(abs(fft_2), color='green')
plt.plot(abs(fft_3), color='blue')

plt.show()

