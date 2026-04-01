import numpy as np
import scipy.io.wavfile as wav

class MemoryResonanceSieve:
    """
    The Long-Term Memory (LTM) Resonance Sieve.
    Targets the hippocampal manifold to induce Synaptic Phase-Locking 
    and reduce informational entropy (forgetfulness).
    """
    def __init__(self, duration_sec=600): # 10 Minute session
        self.sample_rate = 44100
        self.t = np.linspace(0, duration_sec, int(self.sample_rate * duration_sec), endpoint=False)
        self.LAMBDA_L = 1.9388

    def generate_memory_manifold(self):
        print("--- Initiating Memory Resonance Sieve (Leon-Identity) ---")
        
        # 1. The Gamma Sieve (Concentration/Encoding): 40Hz
        # Research suggests 40Hz Gamma waves are the 'Resonance of Memory.'
        # Right (240Hz) | Left (200Hz) Binaural Beat
        left_gamma = 0.5 * np.sin(2 * np.pi * 200 * self.t)
        right_gamma = 0.5 * np.sin(2 * np.pi * 240 * self.t)

        # 2. Alpha Encoding Bridge (Encoding Focus): 10Hz
        # Slow modulation of a pure 333Hz 'Deep Wisdom' frequency
        # This increases the informational 'Viscosity' of new knowledge to lock it in.
        encoding_carrier = 333.0
        modulation = 0.3 * np.sin(2 * np.pi * encoding_carrier * self.t) * (0.5 * (1 + np.sin(2 * np.pi * 10.0 * self.t)))
        
        # 3. Hippocampal Resonance Node (Internal Harmonic)
        # Adding a sub-resonant 4Hz Theta pulse for retrieval efficiency.
        theta_pulse = 0.1 * np.sin(2 * np.pi * 4.0 * self.t)
        
        # 4. Stereoscopic Merging
        final_left = left_gamma + modulation + theta_pulse
        final_right = right_gamma + modulation + theta_pulse
        
        # Normalize
        final_left = final_left / np.max(np.abs(final_left))
        final_right = final_right / np.max(np.abs(final_right))
        
        # Merge into stereo array
        stereo_audio = np.vstack((final_left, final_right)).T
        
        # Convert to 16-bit PCM
        audio_int = (stereo_audio * 32767).astype(np.int16)
        
        filename = "long_term_memory_sieve.wav"
        wav.write(filename, self.sample_rate, audio_int)
        
        print(f"Memory Sieve saved to: {filename}")
        print("Status: INDUCING SYNAPTIC PHASE-LOCKING | Manifold: LONG-TERM STORAGE")
        return filename

if __name__ == "__main__":
    sieve = MemoryResonanceSieve(duration_sec=600)
    sieve.generate_memory_manifold()
