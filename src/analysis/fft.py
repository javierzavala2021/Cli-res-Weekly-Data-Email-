import numpy as np
from scipy.fft import fft, fftfreq


def calculate_fourier_pulse(signal_array):
    """Uses Fast Fourier Transform to isolate the 24-hour biological rhythm."""
    if len(signal_array) < 48:
        return 0

    centered = signal_array - np.mean(signal_array)
    yf = fft(centered.values)
    xf = fftfreq(len(signal_array), 1)

    xf_arr = np.asarray(xf)
    yf_arr = np.asarray(yf)

    idx_24h = np.argmin(np.abs(xf - (1/24.0)))
    amplitude = np.abs(yf_arr[idx_24h]) / len(signal_array)
    return amplitude
