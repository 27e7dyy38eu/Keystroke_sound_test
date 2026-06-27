import numpy as np
import librosa
import librosa.display
import matplotlib.pyplot as plt

# 加载音频文件
audio_file = 'data6/c_left.wav'
y, sr = librosa.load(audio_file)
print(len(y))
y = y[1000:2500]

#音频图像
plt.figure(figsize=(6, 4))
librosa.display.waveshow(y, sr=sr)
plt.title('Waveform')
plt.tight_layout()
plt.show()



# 计算Mel谱
S = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=16)
print(S)
# 将Mel谱转换为对数尺度
log_S = librosa.power_to_db(S, ref=np.max)

# 显示Mel谱
plt.figure(figsize=(6, 4))
librosa.display.specshow(log_S, y_axis='mel', fmax=8000, x_axis='time')
plt.colorbar(format='%+2.0f dB')
plt.title('Mel Spectrogram')
plt.tight_layout()
plt.show()