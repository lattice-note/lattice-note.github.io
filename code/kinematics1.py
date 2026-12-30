import matplotlib.pyplot as plt
import numpy as np
t = np.linspace(0,5,500)
x_t = t**3 - 6*t**2 + 9 *t
v_t = 3*t**2 - 12*t + 9
a_t = 6*t - 12

fig, ax = plt.subplots(figsize=(7, 5))

ax.plot(t, x_t, label=r"$x = t^3 - 6t^2 + 9t$", linewidth=2)
ax.plot(t, v_t, label=r"$v = 3t^2 - 12t + 9$", linewidth=2)
ax.plot(t, a_t, label=r"$a = 6t - 12$", linewidth=2)


ax.axhline(0, color="black", linewidth=0.8)
ax.axvline(0, color="black", linewidth=0.8)

ax.grid(True, linestyle="--", alpha=0.6)

ax.set_xlabel("t[s]")
ax.set_ylabel("x[m], v[m/s], a[m/s²]")
ax.legend()
fig.suptitle("Position, Velocity, and Acceleration vs. Time")
plt.tight_layout()
plt.show() 