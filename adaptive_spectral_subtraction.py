import numpy as np
import librosa
import matplotlib.pyplot as plt


def adaptive_spectral_subtraction(y, frame_length=256, hop_length=128, alpha=3, beta=0.01):
    # 将信号转换为帧
    frames = librosa.util.frame(y, frame_length=frame_length, hop_length=hop_length)
    print(frames.shape)
    # 初始化噪声谱估计
    noise_psd = np.zeros(frame_length)

    # 每一帧进行处理
    enhanced_frames = []
    for i in range(frames.shape[1]):
        frame = frames[:, i]
        # 计算当前帧的幅度谱
        X = np.abs(np.fft.fft(frame))
        # 在开始阶段，估计噪声谱
        if i < 5:  # 假设前10帧是噪声
            noise_psd += (X ** 2) / 5
        else:
            # 计算增益函数
            G = np.maximum(1 - (alpha * noise_psd) / (X ** 2 + beta), 0)
            # 应用增益函数到当前帧的幅度谱
            Y = G * X
            # 逆变换回时域
            y_frame = np.fft.ifft(Y).real
            # 添加到增强后的帧列表
            enhanced_frames.append(y_frame)
            # 更新噪声谱估计
            noise_psd = 0.95 * noise_psd + 0.05 * (X ** 2)
    # 合并所有增强后的帧
    enhanced_signal = librosa.util.fix_length(
        librosa.util.frame(np.concatenate(enhanced_frames), frame_length=frame_length, hop_length=hop_length).ravel(order='F'),size=len(y))
    return enhanced_signal

def apply_window(y, window_type='hann'):
    window = np.get_window(window_type, len(y))
    y_windowed = y * window
    return y_windowed



FILE_PATH = 'keystorke/before/q.wav'
# 加载音频文件
y, sr = librosa.load(FILE_PATH, sr=None)

# 应用自适应谱减法
# enhanced_y = adaptive_spectral_subtraction(y)
enhanced_y = apply_window(y, window_type='hann')


#绘制原始音频和增强后的音频的波形图
plt.figure(figsize=(10, 6))
plt.subplot(2, 1, 1)
plt.plot(librosa.frames_to_samples(np.arange(len(y)), hop_length=256), y)
plt.title('Original Audio')
plt.subplot(2, 1, 2)
plt.plot(librosa.frames_to_samples(np.arange(len(enhanced_y)), hop_length=256), enhanced_y)
plt.title('Enhanced Audio')
plt.tight_layout()
plt.show()
