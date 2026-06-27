import os
import sys
import numpy as np
from scipy.io import wavfile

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

def split_channel(wav_path, left_wav_path, right_wav_path):
    """
    通道分离
    :param wav_path: wav音频的路径
    :param left_wav_path: 左声道的wav音频路径
    :param right_wav_path: 右声道的wav音频路径
    :return None:
    """
    try:
        sample_rate, wav_data = wavfile.read(wav_path)
        print(wav_data)
        print(sample_rate)
        left = []
        right = []
        for item in wav_data:
            left.append(item[0])
            right.append(item[1])
        wavfile.write(left_wav_path, sample_rate, np.array(left))
        wavfile.write(right_wav_path, sample_rate, np.array(right))
    except IOError as e:
        print('error is %s' % str(e))
    except:
        print('other error', sys.exc_info())

FILE_INPUT = r'keystorke_2/before'
FILE_LEFT = r'keystorke_2/after/'
FILE_RIGHT = r'keystorke_2/after/'

if __name__ == '__main__':
    file_list = get_file_list(FILE_INPUT)
    print(file_list)
    i = 0
    while i < len(file_list):
        print(file_list[i])
        split_channel(file_list[i], FILE_LEFT + file_list[i][19] +'_left'+ '.wav', FILE_RIGHT + file_list[i][19] +'_right' + '.wav')
        i += 1
