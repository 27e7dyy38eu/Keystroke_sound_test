import wave
import matplotlib.pyplot as plt
import numpy as np


INPUT_FILE_LEFT = r"keystorke/after_4/~enter_right.wav"
INPUT_FILE_RIGHT = r"keystorke/after_4/~enter_left.wav"
FRAME_LENGTH = 1024
HOP_LENGTH = int(FRAME_LENGTH * 0.5)

f_left = wave.open(INPUT_FILE_LEFT, "rb")
f_right = wave.open(INPUT_FILE_RIGHT, "rb")

parameters_left = f_left.getparams()
parameters_right = f_right.getparams()
# print(parameters_left)
sr = parameters_left.framerate
print('采样率：', sr)

str_byte_data_left = f_left.readframes(parameters_left.nframes)
str_byte_data_right = f_right.readframes(parameters_right.nframes)

wave_data_left = np.frombuffer(str_byte_data_left, dtype=np.int16)
wave_data_right = np.frombuffer(str_byte_data_right, dtype=np.int16)
#归一化
wave_data_left = wave_data_left*1.0/(max(abs(wave_data_left)))
wave_data_right = wave_data_right*1.0/(max(abs(wave_data_right)))
#
# wave_data_left = wave_data_left[48000:58000]
# wave_data_right = wave_data_right[48000:58000]
plt.subplot(2, 2, 3)
plt.plot(wave_data_left, label="left", color="red")
plt.subplot(2, 2, 4)
plt.plot(wave_data_right, label="right", color="blue")
plt.subplot(2, 1, 1)
plt.plot(wave_data_left, label="left", color="red", zorder = 1)
plt.plot(wave_data_right, label="right", color="blue", zorder = 2)
plt.title('Waveform')
plt.show()

#时延
correlation = np.correlate(wave_data_left, wave_data_right, mode='full')
max_corr_index = np.argmax(correlation)
time_delay = max_corr_index - (len(wave_data_left) - 1)
TDoAt = time_delay/sr #s
print("TDoAt = ", TDoAt)
# plt.plot(correlation)
# plt.show()
