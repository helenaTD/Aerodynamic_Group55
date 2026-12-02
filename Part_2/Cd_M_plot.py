import numpy as np
import matplotlib.pyplot as plt


rae_info = r"C:\Users\helen\Downloads\TU_DELFT\MSc_FPP\Q1\AircraftAerodynamics\aa_repo\Aerodynamic_Group55\INFO_RAE.txt"
n1611_info =r"C:\Users\helen\Downloads\TU_DELFT\MSc_FPP\Q1\AircraftAerodynamics\aa_repo\Aerodynamic_Group55\INFO_1611.txt"
n1611 = {}
rae = {}


for path, store in [(rae_info, rae), (n1611_info, n1611)]:
    Mach, Cd, Cdw = [], [], []
    with open(path) as f:
        for line in f:
            parts = line.replace("\\", "").split()
            if not parts:
                continue
            if parts[0] == "Ma":                
                Mach.append(float(parts[2]))
            elif parts[0] == "CL":               # "CL = 0.40000 CD = 0.010707 ..."
                Cd.append(float(parts[5]))
            elif parts[0] == "viscous":         
                Cdw.append(float(parts[-1]))
    order = np.argsort(Mach)                     
    store["M"] = np.array(Mach)[order]
    store["CD"] = np.array(Cd)[order]
    #store["CDw"] = np.array(Cdw)[order]



plt.plot(n1611["M"], n1611["CD"], 'o-', label="NACA 1611")
plt.plot(rae["M"],   rae["CD"],   's-', label="RAE 2822")
plt.xlabel("Mach number M")
plt.ylabel("CD")
plt.legend()
plt.grid(True, linewidth=0.4, alpha=0.6)
plt.show()