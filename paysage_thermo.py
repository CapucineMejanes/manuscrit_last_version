import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from scipy.optimize import minimize

def energy_phase(c, c_eq, K):
    delta = c - c_eq
    return 0.5 * np.einsum('i,ij,j->', delta, K, delta)

def gradient_phase(c, c_eq, K):
    return K @ (c - c_eq)

def energy_free(c):
    f0 = energy_phase(c, c0, K0)
    f1 = energy_phase(c, c1, K1)
    return min(f0, f1)

def gradient_free(c):
    f0 = energy_phase(c, c0, K0)
    f1 = energy_phase(c, c1, K1)
    if f0 < f1:
        return gradient_phase(c, c0, K0)
    else:
        return gradient_phase(c, c1, K1)

def plot_ellipse(K, center, ax, color, label):
    eigvals, eigvecs = np.linalg.eigh(K)
    axes_lengths = 1 / np.sqrt(eigvals)
    angle = np.degrees(np.arctan2(eigvecs[1, 0], eigvecs[0, 0]))
    ellipse = Ellipse(xy=center, width=2*axes_lengths[0], height=2*axes_lengths[1],
                      angle=angle, edgecolor=color, fc='none', lw=2, label=label)
    ax.add_patch(ellipse)

# Données fournies
K0 = np.array([[1.4207, 1.6123], [1.6123, 1.9431]]) * 500
K1 = np.array([[6.4636, -9.8138], [-9.8138, 22.7486]]) * 500
c0 = np.array([0.392136, 0.600056])
c1 = np.array([0.510693, 0.023910])

# Grille
c_SiO2_vals = np.linspace(0.2, 0.7, 40)
c_Na2O_vals = np.linspace(0.0, 0.8, 40)
C_SiO2, C_Na2O = np.meshgrid(c_SiO2_vals, c_Na2O_vals)
points = np.stack([C_SiO2.ravel(), C_Na2O.ravel()], axis=1)

# Energie libre minimale
f0_vals = np.array([energy_phase(p, c0, K0) for p in points])
f1_vals = np.array([energy_phase(p, c1, K1) for p in points])
f_min = np.minimum(f0_vals, f1_vals)
F = f_min.reshape(C_SiO2.shape)

# Calcul gradients pour champ vectoriel
grad_x = np.zeros_like(C_SiO2)
grad_y = np.zeros_like(C_Na2O)

for i in range(C_SiO2.shape[0]):
    for j in range(C_SiO2.shape[1]):
        c = np.array([C_SiO2[i,j], C_Na2O[i,j]])
        g = gradient_free(c)
        grad_x[i,j] = g[0]
        grad_y[i,j] = g[1]

# Normaliser vecteurs pour la flèche (optionnel)
norm = np.sqrt(grad_x**2 + grad_y**2)
norm[norm == 0] = 1
grad_x_norm = grad_x / norm
grad_y_norm = grad_y / norm

fig, ax = plt.subplots(figsize=(10,10))

# Carte énergie libre
contour = ax.contourf(C_SiO2, C_Na2O, F, levels=100, cmap='viridis')
cbar = fig.colorbar(contour, ax=ax)
cbar.set_label('Énergie libre quadratique (arb. unités)')

# Ellipses
plot_ellipse(K0, c0, ax, 'blue', 'Phase 0')
plot_ellipse(K1, c1, ax, 'red', 'Phase 1')

# Points d'équilibre
ax.plot(c0[0], c0[1], 'bo', label='Equilibre phase 0', markersize=8)
ax.plot(c1[0], c1[1], 'ro', label='Equilibre phase 1', markersize=8)

# Champ de gradients (flèches)
ax.quiver(C_SiO2, C_Na2O, grad_x_norm, grad_y_norm, color='white', alpha=0.7)

# Calcul chemin minimum d'énergie par descente de gradient inversée
path = [c0]
#current = c0.copy()
step_size = 0.005  # au lieu de 0.001
max_iter = 20000   # plus d'itérations

def plot_eigvecs(K, center, ax, color='black', phase='0'):
    eigvals, eigvecs = np.linalg.eigh(K)

    # Trie par valeur propre croissante
    idx_sorted = np.argsort(eigvals)
    eigvals = eigvals[idx_sorted]
    eigvecs = eigvecs[:, idx_sorted]
    print(eigvecs)
    labels = [r'$\vec{v}_{%s,\lambda^-}$' % phase, r'$\vec{v}_{%s,\lambda^+}$' % phase]

    for i in range(2):
        direction = eigvecs[:, i]
        length = 1 / np.sqrt(eigvals[i])
        length = np.clip(length, 0.01, 0.05)

        start = center - 0.5 * length * direction
        end = center + 0.5 * length * direction

        ax.annotate('', xy=end, xytext=start,
                    arrowprops=dict(facecolor=color, edgecolor=color, width=2.0, headwidth=8, alpha=0.8))
        
        # Position du label, légèrement décalée
        text_pos = end + np.array([-0.005, 0.005])
        ax.text(text_pos[0], text_pos[1], labels[i],color=color, fontsize=14, ha='right', va='bottom', alpha=0.95)



# Tracer les vecteurs propres pour K0 à c0 et K1 à c1
#plot_eigvecs(K0, c0, ax, color='blue')
#plot_eigvecs(K1, c1, ax, color='red')

"""current = c0.copy() + np.array([0.001, 0.001])  # petit déplacement initial

for _ in range(max_iter):
    grad = gradient_free(current)
    current = current - step_size * grad  # descente de gradient
    path.append(current.copy())
    if np.linalg.norm(current - c1) < 1e-4:
        break


path = np.array(path)
ax.plot(path[:,0], path[:,1], 'b-', lw=3, label='Chemin min énergie')
ax.plot(path[:,0], path[:,1], 'bo', markersize=2)

print(f"Nombre d'étapes chemin min: {len(path)}")
print(f"Dernier point chemin min: {path[-1]}")
print(f"Distance finale à c1: {np.linalg.norm(path[-1] - c1)}")
"""
ax.set_xlabel('c_SiO2')
ax.set_ylabel('c_Na2O')
ax.set_title("Paysage thermodynamique: énergie, gradients & chemin minimum")
ax.legend()
ax.grid(True)
ax.set_aspect('equal')

plt.show()


fig, axes = plt.subplots(1, 2, figsize=(10, 5), constrained_layout=True)

def plot_zoom(ax, K, center, color, label):
    plot_ellipse(K, center, ax, color=color, label=None)
    plot_eigvecs(K, center, ax, color=color, phase=label)
    ax.plot(center[0], center[1], 'o', color=color, markersize=8)

    margin = 0.05  # marge plus large
    ax.set_xlim(center[0] - margin, center[0] + margin)
    ax.set_ylim(center[1] - margin, center[1] + margin)
    ax.set_aspect('equal')
    ax.set_xlabel('c_SiO2')
    ax.set_ylabel('c_Na2O')
    ax.grid(True)

plot_zoom(axes[0], K0, c0, 'blue', label='0')
plot_zoom(axes[1], K1, c1, 'red', label='1')

plt.show()



