import numpy as np
import librosa
import os
from scipy.signal import welch
import matplotlib.pyplot as plt

#获取文件列表
def get_file_list(file_dir):
    file_list = []
    for root, dirs, files in os.walk(file_dir):
        for file in files:
            if os.path.splitext(file)[1] == '.wav':
                file_list.append(os.path.join(root, file))
            else:
                continue
    return file_list


INPUT_FILE = r"keystorke/after_4"
file_list = get_file_list(INPUT_FILE)
half_file = []
psd_list = []

i = 0
while i < len(file_list):
    waveform_left, sr_left = librosa.load(file_list[i], sr=None)
    waveform_right, sr_right = librosa.load(file_list[i+1], sr=None)

    frequencies_left, psd_left = welch(waveform_left, fs=sr_left, window='hann', nperseg=256)
    frequencies_right, psd_right = welch(waveform_right, fs=sr_right, window='hann', nperseg=256)

    print(file_list[i])
    print('PSD_mean', (np.mean(psd_left) + np.mean(psd_right)) / 2, 'Hz')
    psd_list.append((np.mean(psd_left) + np.mean(psd_right)) / 2)
    half_file.append(file_list[i][6])
    i += 2

#绘制柱图

lien_1 = [2.384682673550742e-09,1.810416261349701e-09,1.950253070148733e-09,6.740624169943032e-10,8.109037885617454e-10,1.5956753696144688e-09,1.247487890765342e-09,1.3774428264667904e-09,1.385483616722638e-09,1.3676443311183561e-09]
lien_2 = [2.944780419511517e-09,1.066154164952593e-09,1.4817336246863988e-09,1.7605622515404207e-09,1.303215868553309e-09,7.656413281154073e-10,1.1151729539804478e-09,1.1797132160040746e-09,1.5712260381661736e-09]
lien_3 = [8.817766516955317e-10,1.6364599675355862e-09,8.15968292933178e-10,8.364711145958381e-10,9.129144107333786e-10,1.4334250453273967e-09,6.099019622674007e-10]

#计算均值
mean_1 = np.mean(lien_1)
mean_2 = np.mean(lien_2)
mean_3 = np.mean(lien_3)

#计算方差
var_1 = np.var(lien_1)
var_2 = np.var(lien_2)
var_3 = np.var(lien_3)


print('均值',mean_1,mean_2,mean_3)
print('方差',var_1,var_2,var_3)

# COLOR = ['green','blue','blue','green','red']
plt.plot(lien_1, color='red')
plt.plot(lien_2, color='green')
plt.plot(lien_3, color='blue')
plt.title('PSD_mean')
plt.show()