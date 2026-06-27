import wave
import matplotlib.pyplot as plt
import numpy as np


INPUT_FILE_LEFT = r"keystorke/after_1/q_right.wav"
INPUT_FILE_RIGHT = r"keystorke/after_1/q_left.wav"
FRAME_LENGTH = 1024
HOP_LENGTH = int(FRAME_LENGTH * 0.5)

f_left = wave.open(INPUT_FILE_LEFT, "rb")
f_right = wave.open(INPUT_FILE_RIGHT, "rb")

parameters_left = f_left.getparams()
parameters_right = f_right.getparams()
sr = parameters_left.framerate
print('采样率：', sr)

str_byte_data_left = f_left.readframes(parameters_left.nframes)
str_byte_data_right = f_right.readframes(parameters_right.nframes)

wave_data_left = np.frombuffer(str_byte_data_left, dtype=np.int16)
wave_data_right = np.frombuffer(str_byte_data_right, dtype=np.int16)
#归一化
wave_data_left = wave_data_left*1.0/(max(abs(wave_data_left)))
wave_data_right = wave_data_right*1.0/(max(abs(wave_data_right)))

# 切割
# high = 2550
# low = high + 100
# wave_data_left = wave_data_left[high:low]
# wave_data_right = wave_data_right[high:low]

#TDOA记录
#data2
#q total:-0.00033, 1:-0.0019375,2:-0.000979166,3:0.001145833,4:-0.001625, AVG:-0.000849
#w total:-0.0014166, 1:-0.0014166,2:-0.001520833,3:-0.001395833,4:-0.001145833, AVG:-0.0018545
#e total:-0.00125, 1:0.0001875,2:8.333333333333333e-05,3:-0.001270833,4:-0.001229166, AVG:-0.000557
#r total:-0.000125, 1:-0.0004375,2:-0.000125,3:-0.001166,4:0.0010833, AVG:-0.000646
#t total:-0.000166, 1:0.0001875,2:0.0005833,3:-0.000770833,4:-0.000166, AVG:-0.000166
#y total:-0.00075, 1:0.0005,2:0.000166,3:-0.00075,4:-0.0004166, AVG:-0.000501
#u total:0.000479166, 1:8.333333333333333e-05,2:0.000479166,3:2.0833333333333333e-05 ,4:-0.000104166, AVG:0.000479
#i total:0.0001875, 1:0.0029375,2:0.0008125,3:0.00020833,4:0.00020833, AVG:0.0008855
#o total:0.00125, 1:0.00154166,2:-0.000625,3:0.00120833,4:-0.0015833, AVG:0.0001355
#p total:0.001625, 1:0.00077083,2:0.001479166,3:0.00075,4:0.000770833, AVG:0.0009425

plt.subplot(2, 2, 3)
plt.plot(wave_data_left, label="left", color="red")
plt.subplot(2, 2, 4)
plt.plot(wave_data_right, label="right", color="blue")
plt.subplot(2, 1, 1)
plt.plot(wave_data_left, label="left", color="red", zorder = 1)
plt.plot(wave_data_right, label="right", color="blue", zorder = 2)
plt.title('Waveform')
plt.show()

# 计算互相关
correlation = np.correlate(wave_data_left, wave_data_right, mode='full')
plt.plot(wave_data_left, label="left", color="red", zorder = 3)
plt.plot(wave_data_right, label="right", color="blue", zorder = 2)
plt.plot(correlation, label="correlation", color="green", zorder = 1)
plt.title('Cross-correlation')
plt.show()
# 找到互相关结果中的最大值索引
max_corr_index = np.argmax(correlation)
# 计算时间延迟
time_delay = max_corr_index - (len(wave_data_left) - 1)
print("Time delay: ", time_delay/sr, " seconds")

# list_AVG = [-0.000849, -0.0018545, -0.000557, -0.000646, -0.000166, -0.000501, 0.000479, 0.0008855, 0.0001355, 0.0009425]
# list_total = [-0.00033, -0.0014166, -0.00125, -0.000125, -0.000166, -0.00075, 0.000479166, 0.0001875, 0.00125, 0.001625]

# plt.plot(list_AVG, label="AVG", color="green", zorder = 1)
# plt.plot(list_total, label="total", color="red", zorder = 2)
# plt.plot([0,0,0,0,0,0,0,0,0,0],color="black", zorder = 3)
# plt.title('AVG & total')
# plt.show()