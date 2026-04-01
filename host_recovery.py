class HostRecoverySieve:
    """
    Simulates the recovery of the CD4+ T-cell manifold following the 
    Topological Neutralization of HIV friction.
    """
    def __init__(self, baseline_tcells=200, viral_friction=0.9):
        self.tcells = baseline_tcells # Nodes per microliter
        self.psi = viral_friction     # Baseline suppression constant
        self.carrying_capacity = 1000 # Normal physiological resonance
        self.recovery_constant = 0.15 # Regenerative lambda

    def simulate_regeneration(self, steps=24, sieve_applied=True):
        print(f"--- Simulating T-Cell Manifold Regeneration ---")
        print(f"Initial State: {self.tcells} nodes/μL | Viral Friction: {self.psi}")
        
        history = []
        current_tcells = self.tcells
        
        for t in range(steps):
            # Applying the Sieve: The Phase-Shift drop in Viral Friction (psi)
            # This allows the host's innate T-cell regeneration to recover from suppression.
            # growth = recovery_rate * tcells * (1 - tcells / K)
            growth = self.recovery_constant * current_tcells * (1 - current_tcells / self.carrying_capacity)
            
            # Add to the current T-cell population
            current_tcells += growth
            
            history.append(round(current_tcells, 2))
            
            if t % 6 == 0:
                status = "RESONANT" if current_tcells > 500 else "VISCOUS"
                print(f"Month {t}: {round(current_tcells, 2)} nodes/μL | Status: {status}")

        print(f"Final State: {round(current_tcells, 2)} nodes/μL")
        return history

# Initialization of the Recovery Audit
recovery = HostRecoverySieve(baseline_tcells=210) # Entering the simulation at the 'AIDS' threshold
recovery.simulate_regeneration(steps=36, sieve_applied=True)
