import numpy as np
import pandas as pd

def noise(folder):
    noise_data = pd.read_csv(f'{folder}/noise_02_03.csv')
    noise_mean = np.mean(noise_data['Channel A'])
    noise_std = np.std(noise_data['Channel A'])
    return noise_mean, noise_std

def parameters(V2=-0.132):
    noise_mean, noise_std = noise('data_3300_0130/data_refined')
    e = 1.60217e-19
    h = 6.6261e-34
    G0 = 2*e**2/h
    RA = 97400
    RD1 = 3379
    RD2 = 47.7
    Vin = -9.3
    #V2 = RD2/(RD1+RD2)*Vin
    # Using measured V2 voltage
    V_jump = -RA*G0*V2
    dRA = 100
    dV2 = noise_std
    V_jump_unc = V_jump * np.sqrt((dRA/RA)**2 + (dV2/V2)**2)

    print(f'Parameters:\nV_in = {Vin}\nR_D1 = {RD1}\nR_D2 = {RD2}\nR_A = {RA}')
    print(f'V2 = {V2} +/- {dV2}')
    print(f'Zero voltage value: {noise_mean:.5f} +/- {noise_std:.5f}')
    print(f'Voltage jump: {V_jump:.5f} +/- {V_jump_unc:.5f}')

    return V_jump, V_jump_unc

if __name__ == '__main__':
    parameters()