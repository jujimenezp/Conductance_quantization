import os
import numpy as np
import pandas as pd
from matplotlib import pyplot as plt

def plot_cut(filename,i,j):
    data = pd.read_csv(filename)
    time = pd.to_numeric(data.iloc[1:,0])
    voltage = pd.to_numeric(data.iloc[1:,1])
    #print(time.iloc[1])
    print(f'file={filename}\n\
          samples = {len(time)}')

    fig, ax = plt.subplots(1,1,layout='tight')

    ax.set_xlabel('Time')
    ax.set_ylabel('Voltage (V)')
    ax.set_xticks(np.linspace(np.floor(time.iloc[0]),np.ceil(time.iloc[-1]),13))
    ax.set_yticks(np.arange(0,11,1))
    #ax.set_xlim(-500,1000)
    #ax.set_ylim(-0.2,10)
    #ax.yaxis.set_inverted(True)
    ax.plot(time.iloc[i:j],voltage.iloc[i:j],linewidth=1)
    ax.hlines(0,np.floor(time.iloc[0]),np.ceil(time.iloc[-1]),'black','dashed')
    plt.show()

def cut_data(folder,filename,i,j):
    path = f'{folder}/{filename}'
    data = pd.read_csv(path)
    data = data.iloc[i:j]
    data.to_csv(f'{folder}/data_refined/{filename}',index=False)

if __name__ == '__main__':
    index = 163
    i = 0
    j = -1
    folder = 'data_3300_0130/'
    files = sorted(os.listdir(folder))
    filename = files[index]
    path = f'{folder}/{filename}'
    print(filename)
    plot_cut(path,i,j)
    #cut_data(folder, filename, i,j)