from pyhackrf2 import HackRF
from matplotlib import pyplot as plt
import matplotlib.animation as animation
import numpy as np

##################
# MAIN VARIABLES #
##################
sdr = HackRF()
sdr.sample_rate = 2400000
sdr.center_freq = 91.1e6
sdr.freq_correction = 40 # PPM
sdr.gain = 'auto'
fig = plt.figure()
graph_out = fig.add_subplot(1, 1, 1)

def animate(i):
    graph_out.clear()
    samples = sdr.read_samples(128*1024)
    graph_out.psd(samples, NFFT=1024, Fs=sdr.sample_rate/1e6, Fc=sdr.center_freq/1e6)
    plt.xlabel('Frequency(MHz)')
    plt.ylabel('Power(dB)')

try:
    ani = animation.FuncAnimation(fig, animate, interval=5)
    plt.show()
except KeyboardInterrupt:
    pass
finally:
    sdr.close()

