import numpy as np
import librosa
import matplotlib.pyplot as plt
import soundfile as sf


def spectral_subtraction(audio_path, output_path, n_fft=2048, hop_length=512, win_length=None, noise_frames=10,
                         min_value=1e-10):
    # 加载音频文件
    y, sr = librosa.load(audio_path, sr=None)  # y为音频时间序列，sr为采样率
    # 计算短时傅里叶变换（STFT）
    stft = librosa.stft(y, n_fft=n_fft, hop_length=hop_length, win_length=win_length)
    # 将复数STFT转换为幅度谱和相位
    magnitude, phase = librosa.magphase(stft)
    # 估计噪声的功率谱
    noise_stft = stft[:, :noise_frames]
    noise_magnitude, _ = librosa.magphase(noise_stft)
    noise_power = np.mean(np.abs(noise_magnitude) ** 2, axis=1, keepdims=True)
    # 应用谱减法
    enhanced_magnitude = np.maximum(magnitude - noise_power, min_value)
    # 将幅度谱转回复数形式
    enhanced_stft = enhanced_magnitude * phase / np.abs(phase)
    # 反向STFT来恢复音频信号
    output = librosa.istft(enhanced_stft, hop_length=hop_length, win_length=win_length)
    # 保存处理后的音频
    sf.write(output_path, output, sr)
    # 返回增强后的音频信号
    return output

# 可视化原始和增强后的幅度谱（可选）
def plot_spectrogram(y, sr, title):
    D = librosa.amplitude_to_db(np.abs(librosa.stft(y)), ref=np.max)
    plt.figure(figsize=(10, 4))
    librosa.display.specshow(D, sr=sr, x_axis='time', y_axis='log')
    plt.colorbar(format='%+2.0f dB')
    plt.title(title)
    plt.show()

# 使用示例
input_audio_path = 'keystorke/after_1/q_left.wav'
output_audio_path = 'q_left_output.wav'

enhanced_audio = spectral_subtraction(input_audio_path, output_audio_path)

y, sr = librosa.load(input_audio_path, sr=None)
plot_spectrogram(y, sr, "Original Spectrogram")
plot_spectrogram(enhanced_audio, sr, "Enhanced Spectrogram")

#显示原音频和处理后的音频
plt.plot(y, label="Original Audio", color='blue')
plt.plot(enhanced_audio, label="Enhanced Audio", color='red')
plt.title("Audio Signal")
plt.show()


