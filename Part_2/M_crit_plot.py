import matplotlib.pyplot as plt
import numpy as np
import os

gamma =1.4

Cp_min = {}    

Machs = ["020", "030", "060"]
for Mach in Machs:
    path = r"Aerodynamic_Group55/Part_2/data/n1611_M" + Mach + ".txt"
    rows = []
    with open(path) as f:
        for line in f:
            parts = line.split()
            if not parts or line.startswith("#"):
                continue                       
            if len(parts) == 11:               
                rows.append([float(v) for v in parts])
    data = np.array(rows)
    Cp_min[Mach] = data[:, 3].min()

print(Cp_min)

M = np.linspace(0.2, 0.95, 2000)

beta = np.sqrt(1 - M**2)

Cp_pg = {}
for Mach in Machs:
    M0 = int(Mach) / 100
    Cp_pg[Mach] = Cp_min[Mach] * np.sqrt(1 - M0**2) / beta
    


cp_star = 2 / (gamma * M**2) * (((2 + (gamma - 1) * M**2) / (gamma + 1))**(gamma / (gamma - 1)) - 1)

#critical Mach
M_crit_pg ={}
for Mach in Machs:
    M_crit_pg[Mach] = M[np.where(np.abs(Cp_min[Mach]-cp_star)<0.001)]
    print(Mach, ":", M_crit_pg[Mach])

plt.figure()
for Mach in Machs:
    plt.plot(M, Cp_pg[Mach], label="Cp,min Prandtl-Glauert. Mach:" + Mach)
    plt.axvline(M_crit_pg[Mach], linestyle=':', label=f"M_crit = {M_crit_pg[Mach][0]:.3f}")
plt.plot(M, cp_star, 'k--', label="Cp_crit (sonic)")
plt.xlabel("Freestream Mach number M")
plt.ylabel("Cp")
plt.legend()
plt.show()