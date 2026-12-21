import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

WIDTH, HEIGHT = 700, 450
RADIUS = 24
TRAIL_LEN = 32

state = {
    "x": WIDTH * 0.35,
    "y": HEIGHT - 90,
    "vx": 240.0,
    "vy": 80.0,
    "gravity": -980.0,
    "bounce": 0.82,
    "friction": 0.992,
    "bounces": 0,
    "last_t": None,
}

plt.style.use("dark_background")
fig, ax = plt.subplots(figsize=(8, 5.2))
fig.patch.set_facecolor("#0b1120")
ax.set_facecolor("#111c33")

ax.set_xlim(0, WIDTH)
ax.set_ylim(0, HEIGHT)
ax.set_aspect("equal")
ax.set_xticks(np.arange(0, WIDTH + 1, 100))
ax.set_yticks(np.arange(0, HEIGHT + 1, 75))
ax.grid(True, linestyle="--", linewidth=0.5, color="#334155", alpha=0.45)

for spine in ax.spines.values():
    spine.set_color("#475569")
    spine.set_linewidth(1.2)

ax.tick_params(colors="#94a3b8", labelsize=9)
ax.set_title(
    "Bouncing Ball  •  Click to launch  •  Press R to reset",
    color="#f1f5f9",
    fontsize=12,
    pad=12,
    fontweight="bold",
)

# Subtle floor shadow (scales with height above floor)
shadow, = ax.plot([], [], color="#020617", linewidth=10, solid_capstyle="round", alpha=0.55)

# Fading motion trail segments
trail_lines = []
for i in range(TRAIL_LEN):
    frac = (i + 1) / TRAIL_LEN
    line, = ax.plot(
        [], [],
        color="#38bdf8",
        linewidth=1.2 + 4.5 * frac,
        alpha=0.04 + 0.32 * (frac ** 1.6),
        solid_capstyle="round",
    )
    trail_lines.append(line)

# Layered ball: outer glow + main body + specular highlight
glow = plt.Circle((state["x"], state["y"]), RADIUS * 1.35, color="#38bdf8", alpha=0.16, zorder=3)
ball = plt.Circle((state["x"], state["y"]), RADIUS, facecolor="#38bdf8", edgecolor="#e0f2fe", linewidth=1.8, zorder=4)
highlight = plt.Circle(
    (state["x"] - RADIUS * 0.3, state["y"] + RADIUS * 0.3),
    RADIUS * 0.24,
    facecolor="#ffffff",
    edgecolor="none",
    alpha=0.65,
    zorder=5,
)
ax.add_patch(glow)
ax.add_patch(ball)
ax.add_patch(highlight)

hud = ax.text(
    14, HEIGHT - 28,
    "Bounces: 0  |  Speed: 0",
    color="#cbd5e1",
    fontsize=9.5,
    bbox=dict(boxstyle="round,pad=0.35", facecolor="#0f172a", edgecolor="#334155", alpha=0.85),
    zorder=6,
)

history = [(state["x"], state["y"])]

def reset_ball():
    state["x"] = WIDTH * 0.35
    state["y"] = HEIGHT - 90
    state["vx"] = 240.0
    state["vy"] = 80.0
    state["bounces"] = 0
    state["last_t"] = None
    history.clear()
    history.append((state["x"], state["y"]))

def on_click(event):
    if event.inaxes != ax or event.xdata is None or event.ydata is None:
        return
    state["vx"] = (event.xdata - state["x"]) * 3.0
    state["vy"] = (event.ydata - state["y"]) * 3.0

def on_key(event):
    if event.key and event.key.lower() == "r":
        reset_ball()

fig.canvas.mpl_connect("button_press_event", on_click)
fig.canvas.mpl_connect("key_press_event", on_key)

def update(frame):
    now = frame / 60.0
    dt = (1 / 60.0) if state["last_t"] is None else min(now - state["last_t"], 0.05)
    state["last_t"] = now

    state["vy"] += state["gravity"] * dt
    state["x"] += state["vx"] * dt
    state["y"] += state["vy"] * dt

    # Walls
    if state["x"] - RADIUS < 0:
        state["x"] = RADIUS
        state["vx"] = -state["vx"] * state["bounce"]
        state["bounces"] += 1
    elif state["x"] + RADIUS > WIDTH:
        state["x"] = WIDTH - RADIUS
        state["vx"] = -state["vx"] * state["bounce"]
        state["bounces"] += 1

    # Ceiling
    if state["y"] + RADIUS > HEIGHT:
        state["y"] = HEIGHT - RADIUS
        state["vy"] = -state["vy"] * state["bounce"]
        state["bounces"] += 1

    # Floor
    if state["y"] - RADIUS < 0:
        state["y"] = RADIUS
        if abs(state["vy"]) > 40:
            state["bounces"] += 1
        state["vy"] = -state["vy"] * state["bounce"]
        state["vx"] *= state["friction"]
        if abs(state["vy"]) < 25:
            state["vy"] = 0.0

    # Squash-and-stretch near floor impact
    clearance = max(0.0, (state["y"] - RADIUS) / 55.0)
    squash = 1.0 - 0.22 * np.exp(-clearance * 3.0)
    stretch = 1.0 / np.sqrt(squash)
    angle_deg = np.degrees(np.arctan2(state["vy"], state["vx"])) if abs(state["vy"]) > 30 else 0.0

    # Update ball & glow
    x, y = state["x"], state["y"]
    ball.center = (x, y)
    glow.center = (x, y)
    glow.radius = RADIUS * (1.28 + 0.12 * np.sin(frame * 0.12))
    highlight.center = (x - RADIUS * 0.32 * stretch, y + RADIUS * 0.32 * squash)

    # Update shadow on floor
    height_ratio = np.clip(1.0 - (y - RADIUS) / HEIGHT, 0.15, 1.0)
    shadow_half = RADIUS * (0.45 + 0.65 * height_ratio)
    shadow.set_data([x - shadow_half, x + shadow_half], [3, 3])
    shadow.set_linewidth(4 + 8 * height_ratio)
    shadow.set_alpha(0.15 + 0.45 * height_ratio)

    # Update tapered trail
    history.append((x, y))
    if len(history) > TRAIL_LEN + 1:
        history.pop(0)

    pts = history[-(TRAIL_LEN + 1):]
    for i, line in enumerate(trail_lines):
        if i + 1 < len(pts):
            p0, p1 = pts[i], pts[i + 1]
            line.set_data([p0[0], p1[0]], [p0[1], p1[1]])
        else:
            line.set_data([], [])

    speed = np.hypot(state["vx"], state["vy"])
    hud.set_text(f"Bounces: {state['bounces']}  |  Speed: {speed:5.0f}")
    return ()

anim = FuncAnimation(fig, update, interval=1000 / 60, blit=False, cache_frame_data=False)
plt.tight_layout()
plt.show()