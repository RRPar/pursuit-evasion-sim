"""Visualizes 2D target and interceptor trajectories and traj_2d.csv."""

# Import NumPy for CSV array loading
import numpy as np
# Import MatPlotLib for 2D trajectory plotting
import matplotlib.pyplot as plt
# Import FuncAnimation to get a live animation
from matplotlib.animation import FuncAnimation

# array = load data from CSV without commas and skipping the first row
data = np.loadtxt("traj_2d.csv", delimiter=",", skiprows=1)

# Slice columns into seperate 1D arrays
t = data[:, 0]
tx = data[:, 1]
ty = data[:, 2]
ix = data[:, 3]
iy = data[:, 4]
tv = data[:, 5]
iv = data[:, 6]

# Set size of plot
plt.figure(figsize=(8, 6))

# Draw target trajectory
plt.plot(tx, ty, "r--", label=f"Target ({tv[-1]:.1f} m/s)")

# Draw interceptor trajectory
plt.plot(ix, iy, "b-", linewidth=2, label=f"Interceptor ({iv[-1]:.1f} m/s)")

# Starting points
plt.scatter(tx[0], ty[0], marker="X", s=100, label="Target Start")
plt.scatter(ix[0], iy[0], marker="X", s=100, label="Interceptor Start")

# Final interception points
plt.scatter(tx[-1], ty[-1], marker="X", s=100, label="Target End")
plt.scatter(ix[-1], iy[-1], marker="X", s=100, label="Interceptor End")

# prevents Matplotlib from stretching the X and Y axis, making turns look
# sharper or flatter then they actually are.
plt.axis("equal")

# making labels and fixing aspect ratio
plt.xlabel("X Position (m)")
plt.ylabel("Y Position (m)")
plt.title("Week 1: First 2D Pure Pursuit Engagement")
plt.grid(True)
plt.legend()

# Save to disk
plt.savefig("week1_first_pursuit.png", dpi=150)


fig, ax = plt.subplots(figsize=(8, 6))
ax.set_aspect("equal")
ax.set_xlim(min(tx.min(), ix.min()) - 50, max(tx.max(), ix.max()) + 50)
ax.set_ylim(min(ty.min(), iy.min()) - 50, max(ty.max(), iy.max()) + 50)
plt.xlabel("X Position (m)")
plt.ylabel("Y Position (m)")
plt.grid(True)

target_trail, = ax.plot([], [], "r--", label=f"Target ({tv[-1]:.1f} m/s)")
int_trail, = ax.plot([], [], "b-", linewidth=2, label=f"Interceptor ({iv[-1]:.1f}) m/s)")
target_dot, = ax.plot([], [], "ro", markersize=8)
int_dot, = ax.plot([], [], "bo", markersize=8)

ax.legend()


def update(frame):
    """Update target and interceptor trail lines and position markers"""
    target_trail.set_data(tx[:frame + 1], ty[: frame + 1])
    int_trail.set_data(ix[:frame + 1], iy[:frame + 1])

    target_dot.set_data([tx[frame]], [ty[frame]])
    int_dot.set_data([ix[frame]], [iy[frame]])

    return target_trail, int_trail, target_dot, int_dot


anim = FuncAnimation(fig, update, frames=range(0, len(t), 10), interval=20, blit=True, repeat=False)
# Display Image
plt.show()
