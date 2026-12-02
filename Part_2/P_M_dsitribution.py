import matplotlib.pyplot as plt
import numpy as np

M030path = r"C:\Users\david\Desktop\Uni\FPP\Aircraft Aereodynamics\Aerodynamic_Group55\Part_2\data\n1611_M030.txt"
M075path = r"C:\Users\david\Desktop\Uni\FPP\Aircraft Aereodynamics\Aerodynamic_Group55\Part_2\data\n1611_M075.txt"

def load_split(path):
    x = []
    s = []
    M = []
    cp = []

    with open(path) as f:
        next(f)
        for line in f:
            parts = line.split()
            if not parts:
                continue
            vals = [float(p) for p in parts]
            x.append(vals[0])
            s.append(vals[2])
            M.append(vals[-1])
            cp.append(vals[3])

    x = np.array(x)
    s = np.array(s)
    M = np.array(M)
    cp = np.array(cp)

    # s = 0 at the two leading edges, the second one starts the lower surface
    i_low = np.where(s == 0)[0][1]

    x_top, M_top, cp_top = x[:i_low], M[:i_low], cp[:i_low]
    x_bot, M_bot, cp_bot = x[i_low:], M[i_low:], cp[i_low:]

    # drop the wake (x > 1)
    m_top = x_top <= 1
    m_bot = x_bot <= 1

    return x_top[m_top], M_top[m_top], cp_top[m_top], x_bot[m_bot], M_bot[m_bot], cp_bot[m_bot]

x030_top, M030_top, cp030_top, x030_bot, M030_bot, cp030_bot = load_split(M030path)
x075_top, M075_top, cp075_top, x075_bot, M075_bot, cp075_bot = load_split(M075path)

plt.plot(x030_top, M030_top, label="M = 0.3 top", color="red")
plt.plot(x030_bot, M030_bot, label="M = 0.3 bottom", color="red", linestyle="--")
plt.plot(x075_top, M075_top, label="M = 0.75 top", color="blue")
plt.plot(x075_bot, M075_bot, label="M = 0.75 bottom", color="blue", linestyle="--")
plt.xlabel("x")
plt.ylabel("Mach")
plt.legend()
plt.show()

plt.plot(x030_top, cp030_top, label="M = 0.3 top", color="red")
plt.plot(x030_bot, cp030_bot, label="M = 0.3 bottom", color="red", linestyle="--")
plt.plot(x075_top, cp075_top, label="M = 0.75 top", color="blue")
plt.plot(x075_bot, cp075_bot, label="M = 0.75 bottom", color="blue", linestyle="--")
plt.xlabel("x")
plt.ylabel("Cp")
plt.legend()
plt.gca().invert_yaxis()
plt.show()