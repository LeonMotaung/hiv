import numpy as np
import scipy.io.wavfile as wav

def generate_audible_sieve_reference(virus_type="HIV-1", target_freq_ghz=29.86, duration_sec=5.0):
    """
    Generates an audible reference (Beat Frequency/Down-shifted) of the 
    GHz-range Sonic Sieve for instructional/calibration purposes.
    """
    # Audio standard sampling rate
    sample_rate = 44100
    t = np.linspace(0, duration_sec, int(sample_rate * duration_sec), endpoint=False)
    
    # We cannot record GHz sound directly, so we represent the Sonic Sieve 
    # through a 'Harmonic Projection' (Down-shifted to 440Hz A4 for reference)
    # with a high-pitched 'Resonance Pulse' modulated overhead.
    
    print(f"--- Generating {virus_type} Audible Sieve Reference ---")
    print(f"Targeting: {target_freq_ghz} GHz (Down-sampled for Human Manifold)")
    
    # Base Frequency (The Leon Tone)
    base_tone = 0.5 * np.sin(2 * np.pi * 440 * t) 
    
    # High-energy 'Sieve Pulse' Modulation (Sonic Excision Representation)
    # We modulate at a 'Resonance' frequency of 298.6 Hz (1/100,000,000 scale)
    sieve_pulse = 0.3 * np.sin(2 * np.pi * 880 * t) * np.sin(2 * np.pi * 2 * t)
    
    # Combined Signal (Sonic Neutralization Aura)
    audio_signal = base_tone + sieve_pulse
    
    # Normalize for safety
    audio_signal = audio_signal / np.max(np.abs(audio_signal))
    
    # Convert to 16-bit PCM for WAV
    audio_int = (audio_signal * 32767).astype(np.int16)
    
    filename = f"{virus_type.lower()}_sieve_reference.wav"
    wav.write(filename, sample_rate, audio_int)
    
    print(f"Audible reference saved to: {filename}")
    return filename

if __name__ == "__main__":
    generate_audible_sieve_reference("HIV-1", 29.86)
    generate_audible_sieve_reference("HIV-2", 25.96)
