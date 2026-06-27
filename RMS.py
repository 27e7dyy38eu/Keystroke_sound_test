import librosa
import matplotlib.pyplot as plt
import numpy as np

INPUT_FILE1 = r"keystorke/before/e.wav"
INPUT_FILE2 = r"keystorke/before/s.wav"
INPUT_FILE3 = r"keystorke/before/z.wav"

RMS_THRESHOLD = 0.0075
RMS_UPPER_BOUND = 4
RMS_LOWER_BOUND = 20
FRAME_LENGTH = 8192
HOP_LENGTH = int(FRAME_LENGTH * 0.5)

#计算 RMS
waveform_1, sr_1 = librosa.load(INPUT_FILE1, sr=None)
waveform_2, sr_2 = librosa.load(INPUT_FILE2, sr=None)
waveform_3, sr_3 = librosa.load(INPUT_FILE3, sr=None)

# plt.plot(waveform_1, label="e", color="red")
# plt.plot(waveform_2, label="s", color="green")
# plt.plot(waveform_3, label="z", color="blue")
# plt.show()

RMS_1 = librosa.feature.rms(y=waveform_1, frame_length=FRAME_LENGTH, hop_length=HOP_LENGTH)
RMS_2 = librosa.feature.rms(y=waveform_2, frame_length=FRAME_LENGTH, hop_length=HOP_LENGTH)
RMS_3 = librosa.feature.rms(y=waveform_3, frame_length=FRAME_LENGTH, hop_length=HOP_LENGTH)

RMS_1 = np.mean(RMS_1, axis=0)
RMS_2 = np.mean(RMS_2, axis=0)
RMS_3 = np.mean(RMS_3, axis=0)

# print(RMS_left, RMS_right,(RMS_left+RMS_right)/2)
#显示label
plt.title("Time-RMS")
plt.xlabel("Time")
plt.ylabel("RMS")
plt.plot(RMS_1, label="e", color="red")
plt.plot(RMS_2, label="s", color="green")
plt.plot(RMS_3, label="z", color="blue")
plt.legend()
plt.show()

