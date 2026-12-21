# 🏀 Bouncing Ball Animation using **Python** and **Matplotlib**

---

## 🌟 Project Overview

This project is a small interactive 2D bouncing-ball simulation. It uses Python and Matplotlib to animate a ball moving inside a box, responding to gravity and bouncing off the walls, ceiling, and floor.

---

## 🎯 Features

- Animate the ball with gravity and velocity.
- Bounce off the box boundaries with energy loss.
- Reduce horizontal speed slightly when the ball hits the floor.
- Launch the ball in a new direction by clicking inside the plot.
- Reset the ball with the **R** key.
- Display a motion trail, glow, floor shadow, bounce count, and speed.

---

## 🖱️ Controls

- **Click inside the plot:** launch or redirect the ball toward the clicked point.
- **Press R:** reset the ball to its starting position and velocity.

---

## 📐 Physics and Animation

The simulation updates the ball's velocity and position on each animation frame:

```text
vertical_velocity += gravity * time_step
position += velocity * time_step
```

When the ball hits a boundary, its velocity reverses and is reduced by the bounce coefficient. On floor contact, horizontal velocity is also reduced by friction.

| Setting | Value |
| --- | ---: |
| Box size | 700 × 450 units |
| Ball radius | 24 units |
| Gravity | -980 units/s² |
| Bounce coefficient | 0.82 |
| Floor friction | 0.992 |

---

## ▶️ How to Run

Install the requirements:

```powershell
python -m pip install numpy matplotlib
```

Run the program from the repository root:

```powershell
python "Bouncing ball/Bouncing ball.py"
```

A Matplotlib window opens with the animation. Close the window to stop the program.

---

## 📸 Output

![Bouncing ball output](Bouncing%20ball/output.png)

---

## 📂 Project Files

- [Python source](Bouncing%20ball/Bouncing%20ball.py)
- [Output screenshot](Bouncing%20ball/output.png)

---

## 📦 Requirements

- Python 3
- NumPy
- Matplotlib

---

## 👤 Author

[Ankita-a-max](https://github.com/Ankita-a-max)
