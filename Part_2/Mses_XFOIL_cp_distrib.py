from pressure_distrib import read_blocks
import numpy as np
import matplotlib.pyplot as plt
import os

data_dir = r"Aerodynamic_Group55/Part_2/data/"

xfoil_files = ["cp_main_aeq.txt", "cp_flap_aeq.txt"]
labels_to_use = ["Main element (alpha_eq = 6.15°)", "Flap (alpha_eq = 4.87°)"]

def read_cp(file_path):
    data = np.loadtxt(file_path, skiprows=3)
    x, cp = data[:, 0], data[:, 2]
    i_le = np.argmin(x)
    return x[: i_le + 1], cp[: i_le + 1], x[i_le:], cp[i_le:]

def read_blocks(file_path):
    blocks, rows = [], []
    with open(file_path) as f:
        for line in f:
            parts = line.replace("\\", "").split()
            if line.startswith("#"):
                continue
            if not parts:
                if rows:
                    blocks.append(np.array(rows)); rows = []
                continue
            if len(parts) == 11:
                rows.append([float(v) for v in parts])
    if rows:
        blocks.append(np.array(rows))
    return blocks            # [main s1, main s2, flap s1, flap s2]

blocks = read_blocks(os.path.join(data_dir, "mbase_M015.txt"))
fig, axes = plt.subplots(1, 2, figsize=(11, 4.5), sharey=True)

for i, ax in enumerate(axes):
    # MSES element in its own chord frame 
    s1, s2 = blocks[2*i], blocks[2*i + 1]
    pts = np.vstack([s1[:, :2], s2[:, :2]])
    te = 0.5 * (s1[-1, :2] + s2[-1, :2])
    le = pts[np.argmax(np.linalg.norm(pts - te, axis=1))]
    chord = te - le
    for s in (s1, s2):
        x_loc = (s[:, :2] - le) @ chord / np.dot(chord, chord)
        ax.plot(x_loc, s[:, 3], color='C0', label="MSES" if s is s1 else None)

    # XFOIL single element at alpha_eq
    xu, cpu, xl, cpl = read_cp(os.path.join(data_dir, xfoil_files[i]))
    ax.plot(xu, cpu, color='C1', label="XFOIL")
    ax.plot(xl, cpl, color='C1')

    ax.set_title(labels_to_use[i])
    ax.set_xlabel("x/c (element)")
    ax.grid(True, linewidth=0.4, alpha=0.6)
    ax.legend()

axes[0].set_ylabel("Cp")
axes[0].invert_yaxis()
plt.tight_layout()
plt.show()