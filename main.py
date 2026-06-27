import wave
import math
import matplotlib.pyplot as plt
import numpy as np
from scipy.fft import fft
import soundfile as sf

INPUT_FILE = "data/data1.wav"
KEYSTROKE = 0.25

f = wave.open(INPUT_FILE, "rb")
parameters = f.getparams()
# 声道数 采样位数 采样率 帧数
# _wave_params(nchannels=, sampwidth=, framerate=, nframes=, comptype='NONE', compname='not compressed')

#数据转换 buffer to numpy array
str_byte_data = f.readframes(parameters.nframes)
# print(str_byte_data)
wave_data = np.frombuffer(str_byte_data, dtype=np.int16)

#归一化&&绘图
# wave_data = wave_data*1.0/(max(abs(wave_data)))

# duration = parameters.nframes/float( parameters.framerate)
# time = np.arange(0, wave_data.shape[0])*duration/float(wave_data.shape[0])

sign_index = list(np.where(wave_data > KEYSTROKE))
sign_index_list = sign_index[0]
sign_index_device_list = []
while len(sign_index_list) != 0:
    sign_index_first = sign_index_list[0]
    sign_index_device_list.append(sign_index_first)
    sign_index_list = list(filter(lambda x: x > sign_index_first + 18000, sign_index_list))
print(sign_index_device_list)
lenth = int(len(sign_index_device_list))
print(lenth)
plt.plot(wave_data)
plt.show()

# for i in range(0, lenth):
#     sign = sign_index_device_list[i]
#     wave_data1 = wave_data[sign - 10000:sign + 18000]
#     time = np.arange(0, wave_data1.shape[0])
#     data = wave_data1.astype(np.float32)
#     sf.write('data/data%d.wav' % (i + 1), data, 44100)

for i in range(0, lenth):
    sign = sign_index_device_list[i]
    wave_data1 = wave_data[sign - 10000:sign + 18000]
    time = np.arange(0, wave_data1.shape[0])
    plt.subplot(8, math.ceil(lenth / 8), i + 1)
    plt.title('data %d' % (i + 1))
    plt.plot(time, wave_data1)
plt.subplots_adjust(hspace=2,wspace=0.5)
plt.show()







# for i in range(0, lenth):
#     sign = sign_index_device_list[i]
#     wave_data1 = wave_data[sign - 10000:sign + 18000]
#     fft_wave_data1 = fft(wave_data1)
#     plt.subplot(8, math.ceil(lenth / 8), i + 1)
#     plt.title('fft %d' % (i + 1))
#     plt.plot(abs(fft_wave_data1))
# plt.subplots_adjust(hspace=2,wspace=0.5)
# plt.show()

