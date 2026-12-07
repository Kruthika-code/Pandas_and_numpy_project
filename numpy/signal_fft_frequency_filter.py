Project Scenario:
You are analyzing vibration sensor telemetry sampled from an industrial turbine motor (1,000 Hz sampling rate over 1.0 second). 
The raw vibration signal contains a healthy 50 Hz shaft rotation wave plus a high-frequency 280 Hz bearing-fault rattle.
Using NumPy's Fast Fourier Transform (np.fft.rfft), isolate the dominant frequency spikes, filter out the 280 Hz fault noise in the frequency domain, 
and reconstruct the clean time-domain signal using np.fft.irfft.

import numpy as np

# Project Scenario:
# Detect dominant vibration frequencies using Fast Fourier Transform (rfft),
# zero out high-frequency bearing noise (> 100 Hz), and reconstruct the clean signal.

# Sampling setup: 1000 Hz over 1.0 second
fs = 1000
t = np.linspace(0, 1.0, fs, endpoint=False)

# Composite signal: 50 Hz healthy shaft rotation (amp 3.0) + 280 Hz bearing noise (amp 1.2)
signal = 3.0 * np.sin(2 * np.pi * 50 * t) + 1.2 * np.sin(2 * np.pi * 280 * t)

# Tasks:
# 1. Compute the one-sided FFT spectrum `fft_vals = np.fft.rfft(signal)` and the
#    corresponding frequency bins `freqs = np.fft.rfftfreq(len(signal), d=1/fs)`.
fft_vals = np.fft.rfft(signal)
freqs = np.fft.rfftfreq(len(signal), d=1 / fs)

# 2. Compute the single-sided amplitude spectrum: `amplitudes = (2.0 / len(signal)) * np.abs(fft_vals)`.
#    Find and print all frequencies (in Hz) where `amplitudes > 0.5` along with their amplitudes.
amplitudes = (2.0 / len(signal)) * np.abs(fft_vals)
dominant_mask = amplitudes > 0.5

print("Detected Dominant Frequencies (Hz):", freqs[dominant_mask])
print("Detected Amplitudes             :", np.round(amplitudes[dominant_mask], 2))

# 3. Create a filtered copy `filtered_fft = fft_vals.copy()` and zero out all frequency
#    components above 100 Hz (`filtered_fft[freqs > 100] = 0`).
filtered_fft = fft_vals.copy()
filtered_fft[freqs > 100] = 0

# 4. Reconstruct the cleaned time-domain signal `clean_signal = np.fft.irfft(filtered_fft)`
#    and verify it matches the pure `50 Hz` reference wave (`3.0 * np.sin(2 * np.pi * 50 * t)`)
#    using `np.allclose(clean_signal, reference_wave)`.
clean_signal = np.fft.irfft(filtered_fft)
reference_wave = 3.0 * np.sin(2 * np.pi * 50 * t)

print("\nClean Signal First 5 Samples:", np.round(clean_signal[:5], 4))
print("Matches Pure 50 Hz Wave     :", np.allclose(clean_signal, reference_wave))

Detected Dominant Frequencies (Hz): [ 50. 280.]
Detected Amplitudes             : [3.  1.2]

Clean Signal First 5 Samples: [0.     0.9271 1.7634 2.4271 2.8532]
Matches Pure 50 Hz Wave     : True
