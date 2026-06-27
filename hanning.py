import librosa
import matplotlib.pyplot as plt
import numpy as np

INPUT_FILE1 = r"keystorke/after_2/d_left.wav"
INPUT_FILE2 = r"keystorke/after_2/d_right.wav"

waveform_1, sr_1 = librosa.load(INPUT_FILE1, sr=None)
waveform_2, sr_2 = librosa.load(INPUT_FILE2, sr=None)


# waveform_1=waveform_1[26000:36000]
# waveform_2=waveform_2[26000:36000]

smooth_1 = [waveform_1[i-2]+waveform_1[i-1]+waveform_1[i]+waveform_1[i+1]+waveform_1[i+2] for i in range(2,len(waveform_1)-2)]
smooth_1 = np.array(smooth_1)
smooth_2 = [waveform_2[i-2]+waveform_2[i-1]+waveform_2[i]+waveform_2[i+1]+waveform_2[i+2] for i in range(2,len(waveform_2)-2)]
smooth_2 = np.array(smooth_2)
#互相关计算时延
correlation = np.correlate(smooth_1, smooth_2, mode='full')
# correlation = np.correlate(waveform_1, waveform_2, mode='full')
delay = np.argmax(correlation) - len(waveform_1) + 1
print("Delay: ", delay)



#显示音频图像
plt.figure(figsize=(10, 4))
plt.subplot(2, 1, 1)
plt.plot(waveform_1, label='Waveform 1', color='red')
plt.plot(waveform_2, label='Waveform 2', color='green')
plt.title('Waveform 1')
plt.subplot(2, 1, 2)
# plt.plot(smooth_1, label='Smoothed Waveform 1', color='red')
# plt.plot(smooth_2, label='Smoothed Waveform 2', color='green')
# plt.title('Smoothed Waveform 1')
plt.show()

























#
#
# TDoA =[3,1,-2,-4,-6,-9, -12,-14,-17,-21,
#         2,-1,-2,-5,-7,-10,-13,-15,-17,
#         1,-2,-4,-7,-9,-11,-13,
#         -8,-24
#        ]
# TDoA_smooth=[2,1,-1,-3,-6,-10,-11,-15,-17,-21,
#         2,-1,-3,-5,-7,-10,-13,-15,-17,
#         1,-2,-4,-7,-9,-11,-12,
#         -8,-24
#              ]
# key_list = ['q', 'w', 'e', 'r', 't', 'y', 'u', 'i', 'o', 'p',
#             'a', 's', 'd', 'f', 'g', 'h', 'j', 'k', 'l',
#             'z', 'x', 'c', 'v', 'b', 'n', 'm',
#             'space','enter']
#
# plt.scatter(key_list, TDoA, label='TDoA', color='red')
# plt.scatter(key_list, TDoA_smooth, label='TDoA_smooth', color='green')
# plt.plot(key_list, TDoA, label='TDoA', color='red')
# plt.plot(key_list, TDoA_smooth, label='TDoA_smooth', color='green')
# plt.show()
