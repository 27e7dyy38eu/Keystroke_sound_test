import os
import wave
import numpy as np

def get_file_list(file_dir):
    """
    获取文件列表
    :param file_dir:
    :return:
    """
    file_list = []
    for root, dirs, files in os.walk(file_dir):
        for file in files:
            if os.path.splitext(file)[1] == '.wav':
                file_list.append(os.path.join(root, file))
            else:
                continue
    return file_list

INPUT_FILE = r"keystorke_2/after"
file_list = get_file_list(INPUT_FILE)
i = 0
while i < len(file_list):
    INPUT_FILE_RIGHT= file_list[i]
    INPUT_FILE_LEFT = file_list[i+1]

    f_left = wave.open(INPUT_FILE_LEFT, "rb")
    f_right = wave.open(INPUT_FILE_RIGHT, "rb")

    parameters_left = f_left.getparams()
    parameters_right = f_right.getparams()
    sr = parameters_left.framerate

    str_byte_data_left = f_left.readframes(parameters_left.nframes)
    str_byte_data_right = f_right.readframes(parameters_right.nframes)

    wave_data_left = np.frombuffer(str_byte_data_left, dtype=np.int16)
    wave_data_right = np.frombuffer(str_byte_data_right, dtype=np.int16)
    # 归一化
    wave_data_left = wave_data_left * 1.0 / (max(abs(wave_data_left)))
    wave_data_right = wave_data_right * 1.0 / (max(abs(wave_data_right)))

    #通过计算互相关计算时间延迟
    correlation = np.correlate(wave_data_left, wave_data_right, mode='full')
    max_corr_index = np.argmax(correlation)
    time_delay = max_corr_index - (len(wave_data_left) - 1)
    TDoAt = time_delay/sr #s
    print("file = ", file_list[i],end=' ')
    print("TDoAt = ", TDoAt)
    i = i + 2