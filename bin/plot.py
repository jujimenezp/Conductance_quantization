import numpy as np
import pandas as pd
import os
from matplotlib import pyplot as plt
import matplotlib as mpl
mpl.rcParams['mathtext.fontset'] = 'stix'
mpl.rcParams['font.family'] = 'STIXGeneral'
mpl.rcParams['font.size'] = 14

def plot_single(filename, save=False, save_folder="images"):
    data = pd.read_csv(filename)
    time = pd.to_numeric(data.iloc[1:,0])
    voltage = pd.to_numeric(data.iloc[1:,1])
    #print(time.iloc[1])

    fig, ax = plt.subplots(1,1,layout='tight')

    #ax.set_title('Voltage when breaking gold contact')
    ax.set_xlabel('Time (ms)', fontsize=16)
    ax.set_ylabel('Voltage (V)', fontsize=16)
    ax.set_xticks(np.linspace(np.floor(time.iloc[0]),np.ceil(time.iloc[-1]),13))
    ax.set_yticks(np.arange(0,11,1))
    ax.set_xlim(-2.5,2.5)
    ax.set_ylim(0,9.7)
    #ax.yaxis.set_inverted(True)
    ax.plot(time,voltage, color='black', linewidth=0.7)
    if save is False:
        plt.show()
    else:
        name = filename.split('/')[-1]
        name = name[:-4]
        plt.savefig(f'{save_folder}/{name}.png', format='png', bbox_inches='tight', dpi=450)
    plt.close()

def make_all_plots(folder):
    files = os.listdir(folder)
    for file in files:
        if file[-4:] == '.csv':
            plot_single(f'{folder}/{file}', save=True, save_folder=f'{folder}/imgs')

if __name__ == "__main__":
    plot_single("data_3300_0130/20260203-0024.csv",save=True, save_folder='data_3300_0130/imgs')
    #make_all_plots("data_3300_0130")
