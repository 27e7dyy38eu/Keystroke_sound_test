import os
import pandas as pd



def get_file_list(file_dir):
    file_list = []
    for root, dirs, files in os.walk(file_dir):
        for file in files:
            if os.path.splitext(file)[1] == '.wav':
                file_list.append(os.path.join(root, file))
            else:
                continue
    return file_list

file_list = get_file_list(r'dataR')
label_list = []
for i in range(len(file_list)):
    label_list.append(file_list[i][6])

dataframe = pd.DataFrame({'label': label_list, 'mel_data': file_list})
dataframe.to_csv("dataR.csv", index=False, sep=',')

