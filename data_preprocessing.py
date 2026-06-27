import math
import librosa
import matplotlib.pyplot as plt
import numpy as np
import soundfile as sf

INPUT_FILE_LEFT = r"keystorke/after_1/q_left.wav"
INPUT_FILE_RIGHT = r"keystorke/after_1/q_right.wav"
RMS_THRESHOLD = 0.0075
RMS_UPPER_BOUND = 4
RMS_LOWER_BOUND = 20
FRAME_LENGTH = 1024
HOP_LENGTH = int(FRAME_LENGTH * 0.5)

#计算 RMS
waveform_left, sr_left = librosa.load(INPUT_FILE_LEFT, sr=None)
waveform_right, sr_right = librosa.load(INPUT_FILE_RIGHT, sr=None)
RMS_left = librosa.feature.rms(y=waveform_left, frame_length=FRAME_LENGTH, hop_length=HOP_LENGTH)
RMS_right = librosa.feature.rms(y=waveform_right, frame_length=FRAME_LENGTH, hop_length=HOP_LENGTH)
RMS_left = np.mean(RMS_left, axis=0)
RMS_right = np.mean(RMS_right, axis=0)
# print(RMS_left, RMS_right,(RMS_left+RMS_right)/2)

plt.plot(RMS_left)
plt.plot(RMS_right)
plt.show()


#
# #能量阈值分割
# sign_index_left = list(np.where(RMS_left > RMS_THRESHOLD))
# sign_index_right = list(np.where(RMS_right > RMS_THRESHOLD))
# sign_index_list_letf = sign_index_left[0]
# sign_index_list_right = sign_index_right[0]
# sign_index_device_list_left = []
# sign_index_device_list_right = []
# while len(sign_index_list_letf) != 0:
#     sign_index_first = sign_index_list_letf[0]
#     sign_index_device_list_left.append(sign_index_first)
#     sign_index_list_letf = list(filter(lambda x: x > sign_index_first + RMS_LOWER_BOUND, sign_index_list_letf))
# # while len(sign_index_list_right) != 0:
# #     sign_index_first = sign_index_list_right[0]
#     sign_index_device_list_right.append(sign_index_first)
#     sign_index_list_right = list(filter(lambda x: x > sign_index_first + RMS_LOWER_BOUND, sign_index_list_right))
# print(sign_index_device_list_left)
# print(sign_index_device_list_right)
# sign_lenth_left = int(len(sign_index_device_list_left))
# sign_lenth_right = int(len(sign_index_device_list_right))
# if sign_lenth_left == sign_lenth_right:
#     sign_lenth = sign_lenth_left
# else:
#     sign_lenth = max(sign_lenth_left, sign_lenth_right)
#
# RMS_len_left = len(RMS_left)
# RMS_len_right = len(RMS_right)
# WAV_len_left = len(waveform_left)
# WAV_len_right = len(waveform_right)
# keyboard = ['q', 'w', 'e', 'r', 't', 'y', 'u', 'i', 'o', 'p', 'a', 's', 'd', 'f', 'g', 'h', 'j', 'k', 'l', 'z', 'x', 'c', 'v', 'b', 'n', 'm', 'space','error','error','error','error','error','error']
#
#
# for i in range(0, sign_lenth):
#     sign_left = sign_index_device_list_left[i]
#     sign_right = sign_index_device_list_right[i]
#     wave_data_left = waveform_left[int(((sign_left - RMS_UPPER_BOUND) / RMS_len_left) * WAV_len_left): int(((sign_left - RMS_UPPER_BOUND) / RMS_len_left) * WAV_len_left + 10000)]
#     wave_data_right = waveform_right[int(((sign_right - RMS_UPPER_BOUND) / RMS_len_right) * WAV_len_right): int(((sign_right - RMS_UPPER_BOUND) / RMS_len_right) * WAV_len_right + 10000)]
#     time = np.arange(0, wave_data_left.shape[0])
#
#     data_left = wave_data_left.astype(np.float32)
#     data_right = wave_data_right.astype(np.float32)
#
#     sf.write('keystorke/singal/p%d_left.wav' % (i+1), data_left, sr_left)
#     sf.write('keystorke/singal/p%d_right.wav' % (i+1), data_right, sr_right)
#
#
#     # sf.write('dataL/%s_left.wav' % (keyboard[i]), data_left, sr_left)
#     # sf.write('dataL/%s_right.wav' % (keyboard[i]), data_right, sr_right)
#
#     plt.subplot(2, math.ceil(sign_lenth / 2), i + 1)
#     plt.title('%s' % (keyboard[i]))
#     plt.plot(time, wave_data_left, label='left', color='red')
#     plt.plot(time, wave_data_right, label='right', color='blue')
# plt.subplots_adjust(hspace=1,wspace=1)
# plt.show()
#

