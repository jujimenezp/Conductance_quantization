import os
import pandas as pd
import matplotlib.pyplot as plt
from parameters import *
import sklearn.mixture as skm
from matplotlib.legend_handler import HandlerTuple
import matplotlib as mpl
mpl.rcParams['mathtext.fontset'] = 'stix'
mpl.rcParams['font.family'] = 'STIXGeneral'
mpl.rcParams['font.size'] = 14

def draw_histogram(data, V_jump, fig, ax, n_bins=100, show=False):
    if fig==None and ax==None:
        fig, ax = plt.subplots(1,1, layout='tight')
    hist = data.hist(column='Channel A', bins=n_bins, ax=ax, label='Data', density=False)
    
    #ax.set_title('Distribution of voltage during contact breaking')
    ax.set_title('')
    ax.set_xlabel('Voltage (V)', fontsize=16)
    ax.set_ylabel('Samples', fontsize=16)
    ax.set_xticks(np.linspace(0,10,11))
    ax.grid(False)
    ax.axvline(9.4, color='red', linewidth=1, label='Saturation voltage')
    if show==True:
        plt.show()

def draw_expected_lines(V_jump, V_jump_unc,fig,ax):
    p1 = ax.axvline(V_jump, color='black', linewidth=1)
    p2 = ax.bar(V_jump, 14500, V_jump_unc, color='black', alpha=0.35)
    for i in range(2,6):
        ax.axvline(i*V_jump, color='black', linewidth=0.8)
        ax.bar((i)*V_jump, 14500, V_jump_unc, color='black', alpha=0.35)
    return p1,p2


def draw_fitted_lines(fit_values,fig,ax):
    p3 = ax.axvline(fit_values[0][0], color='blue', linewidth=1)
    p4 = ax.bar(fit_values[0][0], 14500,  np.sqrt(fit_values[0][1]), color='blue', alpha=0.35)
    for i in range(1,len(fit_values)):
        ax.axvline(fit_values[i][0], color='blue', linewidth=1)
        ax.bar(fit_values[i][0], 14500,  np.sqrt(fit_values[i][1]), color='blue', alpha=0.35)
    return p3, p4

def draw_fit_graph(fit_values, V_jump, V_jump_unc, fig, ax):
    x = np.linspace(1,5,5)
    means = sorted([item[0] for item in fit_values])
    std_devs = [np.sqrt(item[1])/2 for item in sorted(fit_values)]
    V_jumps = [i*V_jump for i in range(1,6)]
    V_jump_unc /= 2
    if fig==None and ax==None:
        fig, ax = plt.subplots(1,1, layout='tight')
    ax.set_xlim(0.8,5.2)
    ax.set_ylim(0,5.5)
    ax.set_xticks(np.linspace(1,5,5))
    ax.set_xlabel('Transmision modes', fontsize=16)
    ax.set_ylabel('Voltage (V)', fontsize=16)
    ax.errorbar(x, means, std_devs, fmt='.r', linestyle='None', elinewidth=1, capsize=3, label='Experimental voltage')
    ax.errorbar(x, V_jumps, V_jump_unc, fmt='.k', linestyle='None', elinewidth=1, capsize=2, label='Expected voltage')
    ax.legend(loc=(0.1,0.82), facecolor='white', framealpha=1)
    for i in range(len(x)):
        print(f'V_{i}: {means[i]} +/- {std_devs[i]}')
    for i in range(len(x)):
        t_prime=np.abs(means[i]-V_jumps[i])/(np.sqrt(std_devs[i]**2 + V_jump_unc**2))
        err = np.abs(means[i]-V_jumps[i])/V_jumps[i]
        print(f"t'({i}): {t_prime}\terr({i}): {err}")
        

def cluster_data(data_voltage, n_components=5, x_min=0.5, x_max=5.5):
    data_voltage.drop(data_voltage[(data_voltage['Channel A'] < x_min) | (data_voltage['Channel A'] > x_max)].index, inplace=True)
    gaussian_mixture = skm.GaussianMixture(n_components=n_components, covariance_type='full',init_params='kmeans', random_state=1, verbose=2)
    gaussians = gaussian_mixture.fit(data_voltage)
    return tuple(zip(gaussians.means_[:,0],gaussians.covariances_[:,0,0]))

if __name__ == '__main__':

    V_jump, V_jump_unc = parameters() 

    folder = 'data_3300_0130/data_refined'
    files = sorted(os.listdir(folder))[10:-10]
    data = pd.DataFrame()

    for i in range(len(files)):
        filename = f'{folder}/{files[i]}'
        buffer = pd.read_csv(filename)
        buffer['Time'] = pd.to_numeric(buffer['Time'].iloc[1:])
        buffer['Channel A'] = pd.to_numeric(buffer['Channel A'].iloc[1:])
        buffer = buffer.loc[buffer['Time'].notna()]
        data = pd.concat([data, buffer], ignore_index=True)
    
    data_voltage =(pd.DataFrame(data['Channel A']))
    fit_values = cluster_data(data_voltage, n_components=5, x_min=0.5, x_max=5.5)

    fig, ax = plt.subplots(1,1,layout='tight')
    ax.set_ylim(0,14500)
    ax.grid(False)
    draw_histogram(data, V_jump, fig, ax)
    #ax.legend(loc='upper right',facecolor='white', framealpha=1)

    p1, p2 = draw_expected_lines(V_jump,V_jump_unc,fig,ax)

    p3, p4 = draw_fitted_lines(fit_values,fig,ax)

    ax.legend([(p1,p2), (p3,p4)], ['Expected voltages', 'GM fit'],facecolor='white', framealpha=1)
    plt.savefig('results/histogram_3300_0130-5.png', format='png', bbox_inches='tight', dpi=450)

    #draw_fit_graph(fit_values,V_jump, V_jump_unc,fig,ax[1])
    #plt.savefig('results/fit2.png', format='png', bbox_inches='tight', dpi=450)

    #plt.show()

    