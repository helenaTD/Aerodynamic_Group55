import numpy as np
import matplotlib.pyplot as plt

data_dir = r"Aerodynamic_Group55/Part_2/data/"
#airfoils = {"NACA 1611": "n1611", "RAE 2822": "rae"}
#Machs = ["020", "030", "040"] # for subsonic
#Machs = ["060", "070", "075", "080"]  #for above Mach crit

#for multielement
airfoils= {"Multielement base" : "mbase"}
Machs= ["015"]


def read_blocks(path):
    blocks, rows = [], []
    with open(path) as f:
        for line in f:
            parts = line.replace("\\", "").split()
            if line.startswith("#"):
                continue
            if not parts:                      # blank line = end of a block
                if rows:
                    blocks.append(np.array(rows))
                    rows = []
                continue
            if len(parts) == 11:               # surface rows only
                rows.append([float(v) for v in parts])
    if rows:
        blocks.append(np.array(rows))
    #return blocks[0], blocks[1]                # upper, lower
    return blocks                     # [main up, main lo, flap up, flap lo]


fig, axes = plt.subplots(1, 2, figsize=(11, 4.5), sharey=True)

for ax, (name, prefix) in zip(axes, airfoils.items()):
    # for i, Mach in enumerate(Machs):
    #     up, lo = read_blocks(data_dir + prefix + "_M" + Mach + ".txt")
    #     ax.plot(up[:, 0], up[:, 3], '-',  color=f'C{i}', label=f"M = {int(Mach)/100:.2f}")
    #     ax.plot(lo[:, 0], lo[:, 3], '--', color=f'C{i}')
    blocks = read_blocks(data_dir + "mbase_M015.txt")
    for i, name in enumerate(["Main element", "Flap"]):
        up, lo = blocks[2*i], blocks[2*i + 1]
        ax.plot(up[:, 0], up[:, 3], '-',  color=f'C{i}', label=name)
        ax.plot(lo[:, 0], lo[:, 3], '--', color=f'C{i}')
    ax.set_title(name)
    ax.set_xlabel("x/c")
    ax.grid(True, linewidth=0.4, alpha=0.6)
    ax.legend()

axes[0].set_ylabel("Cp")
axes[0].invert_yaxis()          # sharey: inverts both panels
#fig.suptitle("Cl = 0.4 (solid: upper, dashed: lower)")
plt.tight_layout()
plt.show()

