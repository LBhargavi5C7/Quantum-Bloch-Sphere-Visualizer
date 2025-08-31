import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.quantum_info import Statevector, partial_trace, DensityMatrix

def plot_bloch_vector(ax, bloch_vec, qubit_idx):
    # Draw Bloch sphere
    u = np.linspace(0, 2*np.pi, 100)
    v = np.linspace(0, np.pi, 100)
    x = np.outer(np.cos(u), np.sin(v))
    y = np.outer(np.sin(u), np.sin(v))
    z = np.outer(np.ones(np.size(u)), np.cos(v))
    ax.plot_surface(x, y, z, color='c', alpha=0.1, linewidth=0)
    # Axes
    ax.quiver(0,0,0, 1,0,0, color='r', arrow_length_ratio=0.05)
    ax.quiver(0,0,0, 0,1,0, color='g', arrow_length_ratio=0.05)
    ax.quiver(0,0,0, 0,0,1, color='b', arrow_length_ratio=0.05)
    # Bloch vector
    ax.quiver(0,0,0, *bloch_vec, color='m', linewidth=2, arrow_length_ratio=0.1)
    ax.set_title(f"Qubit {qubit_idx}")
    ax.set_xlim([-1,1])
    ax.set_ylim([-1,1])
    ax.set_zlim([-1,1])
    ax.set_box_aspect([1,1,1])
    ax.axis('off')

def density_matrix_to_bloch_vector(dm):
    x = 2 * np.real(dm[0,1])
    y = 2 * np.imag(dm[1,0])
    z = np.real(dm[0,0] - dm[1,1])
    return np.array([x, y, z])

def visualize_reduced_bloch_spheres(circuit):
    # Compute the statevector
    state = Statevector.from_instruction(circuit)
    n = circuit.num_qubits
    # Compute reduced density matrices
    fig = plt.figure(figsize=(4*n,4))
    for i in range(n):
        reduced_dm = partial_trace(state, [j for j in range(n) if j != i]).data
        bloch_vec = density_matrix_to_bloch_vector(reduced_dm)
        ax = fig.add_subplot(1, n, i+1, projection='3d')
        plot_bloch_vector(ax, bloch_vec, i)
    plt.tight_layout()
    plt.show()

# Example usage:
if __name__ == "__main__":
    # Example: 2 qubits, entangled
    qc = QuantumCircuit(3)
    qc.y(1)
    qc.h(0)
    qc.cx(0,1)
    visualize_reduced_bloch_spheres(qc)
    
