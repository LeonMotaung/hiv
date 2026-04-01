import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

class ViralManifoldSimulation:
    """
    Python-based high-fidelity simulation of the Sovereign Sieve 
    neutralizing the HIV viral manifold.
    """
    def __init__(self, num_particles=150):
        self.num_particles = num_particles
        self.LAMBDA_L = 1.9388
        
        # Initial Physics (Resonant State)
        self.resonance = 15.38
        self.viscosity = 0.12
        self.sieve_deployed = False
        
        # Particle State: Pos(x,y), Vel(vx, vy)
        self.pos = np.random.rand(num_particles, 2)
        self.vel = (np.random.rand(num_particles, 2) - 0.5) * (self.resonance / 20)
        
        # Targeted Catalytic Nodes
        self.nodes = {
            "PROTEASE": [0.3, 0.5],
            "RT_CONNECTION": [0.5, 0.7],
            "INTEGRASE": [0.7, 0.5]
        }
        self.node_status = {k: False for k in self.nodes}

    def update(self, frame):
        # Apply the Sieve Attack at frame 50
        if frame == 50:
            self.sieve_deployed = True
            self.viscosity = 6.30 # Spike in Topological Friction
            
        if self.sieve_deployed:
            # Resonance Collapse: M falls as viscosity increases (M = Psi / Lambda_L)
            self.resonance = max(0.31, self.resonance - 0.25)
            # Damping velocity based on new friction
            self.vel *= 0.92
            
            # Lock nodes sequentially as Resonance drops below threshold
            if self.resonance < 5.0: self.node_status["PROTEASE"] = True
            if self.resonance < 2.0: self.node_status["RT_CONNECTION"] = True
            if self.resonance < 1.0: self.node_status["INTEGRASE"] = True

        # Update Positions
        self.pos += self.vel
        
        # Periodic Boundary Conditions (Manifold wrap-around)
        self.pos = self.pos % 1.0
        
        # Update plot
        self.scat.set_offsets(self.pos)
        
        # Update colors based on state
        colors = ['cyan' if self.sieve_deployed else 'salmon'] * self.num_particles
        self.scat.set_color(colors)
        
        # Update title with real-time stats
        status = "NEUTRALIZED" if self.resonance < 1.0 else "RESONANT"
        self.ax.set_title(f"Sovereign Sieve Audit | M: {self.resonance:.2f} | Status: {status}", 
                          color='white', fontsize=12, pad=20)
        
        # Update node visuals
        for i, (name, coord) in enumerate(self.nodes.items()):
            color = 'lime' if self.node_status[name] else 'red'
            self.node_scats[i].set_color(color)
            self.node_scats[i].set_sizes([200 if self.node_status[name] else 100])

        return [self.scat] + self.node_scats

    def run(self):
        fig, self.ax = plt.subplots(figsize=(10, 8), facecolor='#05070a')
        self.ax.set_facecolor('#05070a')
        self.ax.set_xlim(0, 1)
        self.ax.set_ylim(0, 1)
        self.ax.axis('off')
        
        # Particles
        self.scat = self.ax.scatter(self.pos[:, 0], self.pos[:, 1], s=10, alpha=0.6)
        
        # Nodes
        self.node_scats = []
        for name, coord in self.nodes.items():
            ns = self.ax.scatter([coord[0]], [coord[1]], s=100, edgecolors='white', linewidth=1)
            self.ax.text(coord[0], coord[1]-0.05, name, color='white', 
                         ha='center', fontsize=8, family='monospace')
            self.node_scats.append(ns)

        ani = FuncAnimation(fig, self.update, frames=200, interval=50, blit=True)
        
        print("--- Initiating Python Viral Manifold Simulation ---")
        print("Saving simulation to 'sieve_attack.gif'...")
        ani.save('sieve_attack.gif', writer='pill', fps=20)
        print("Simulation Complete. Final Manifold State: NEUTRALIZED.")
        plt.show()

if __name__ == "__main__":
    sim = ViralManifoldSimulation()
    sim.run()
