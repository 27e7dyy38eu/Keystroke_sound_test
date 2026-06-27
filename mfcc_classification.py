import numpy as np
import librosa
import torch
import torch.nn as nn
import torch
FILE_LIST = ['data/data1_right.wav', 'data/data1_left.wav', 'data/data2_right.wav', 'data/data2_left.wav', 'data/data3_right.wav', 'data/data3_left.wav', 'data/data4_right.wav', 'data/data4_left.wav', 'data/data27_right.wav', 'data/data27_left.wav', 'data/data28_right.wav', 'data/data28_left.wav']
a = torch.tensor([[0, 1]]).float()
b = torch.tensor([[1, 0]]).float()
LABEL_LIST = [a,a,a,a,a,a,a,a,a,a,b,b]



class Model(nn.Module):
    def __init__(self, input_size=20*13):
        super(Model, self).__init__()
        self.flatten = nn.Flatten()
        self. linear1 = nn.Linear(input_size, int(input_size / 2))
        self.relu = nn.ReLU()
        self.linear2 = nn.Linear(int(input_size / 2), 2)
        self.softmax = nn.Softmax(dim=1)

    def forward(self, x):
        x = self.flatten(x)
        x = self.linear1(x)
        x = self.relu(x)
        x = self.linear2(x)
        x = self.softmax(x)
        return x

data_list = []
for file in FILE_LIST:
    #mfcc
    wavefrom, sr = librosa.load(file, sr=None)
    mfccs = librosa.feature.mfcc(y=wavefrom, sr=sr, n_mfcc=13)
    #data
    data = torch.from_numpy(mfccs)
    data_list.append(data.unsqueeze(0).unsqueeze(0))

model_test = Model()
epoch = int(input('输入训练轮数：'))
loss_fn = nn.CrossEntropyLoss()
learning_rate = 0.005
optimizer = torch.optim.SGD(model_test.parameters(), lr=learning_rate)

for epoch in range(epoch):
    #训练
    for data, label in zip(data_list, LABEL_LIST):
        #model
        mfcc_conv = model_test(data.unsqueeze(0).unsqueeze(0))
        #loss
        loss = loss_fn(mfcc_conv, label)
        #反向传播
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()


    print('训练轮数：{}，损失函数：{}'.format(epoch, loss.item()))
