import tkinter as tk
import serial

PORT = "COM3"
BAUD = 115200

ser = serial.Serial(PORT, BAUD, timeout=0)

root = tk.Tk()
root.title("PocketLab")
root.geometry("460x440")

title = tk.Label(root, text="PocketLab", font=("Segoe UI", 20, "bold"))
title.pack(pady=16)

temp_label = tk.Label(root, text="--.- °C", font=("Segoe UI", 36, "bold"))
temp_label.pack()

humidity_label = tk.Label(root, text="Humidity -- %", font=("Segoe UI", 16))
humidity_label.pack(pady=8)

status_label = tk.Label(root, text="Reading ka intezaar hai...", fg="gray")
status_label.pack(pady=8)

history = []

canvas = tk.Canvas(root, width=400, height=140, bg="white",
                   highlightthickness=1, highlightbackground="#cccccc")
canvas.pack(pady=12)

def draw_graph():
    canvas.delete("all")
    if len(history) < 2:
        canvas.create_text(200, 70, text="Graph ban raha hai...", fill="gray")
        return

    lo = min(history) - 0.5
    hi = max(history) + 0.5

    points = []
    for i, value in enumerate(history):
        x = 10 + i * (380 / 59)
        y = 130 - (value - lo) / (hi - lo) * 120
        points.extend([x, y])

    canvas.create_line(points, fill="#e65100", width=2, smooth=True)
    canvas.create_text(24, 12, text=f"{hi:.1f}", fill="gray", font=("Segoe UI", 8))
    canvas.create_text(24, 128, text=f"{lo:.1f}", fill="gray", font=("Segoe UI", 8))

def poll_serial():
    while ser.in_waiting:
        line = ser.readline().decode(errors="ignore").strip()

        if line == "ERR,DHT":
            status_label.config(text="Sensor se reading nahi mili", fg="red")
            continue

        if not line.startswith("DATA,"):
            continue

        _, temp_text, humidity_text = line.split(",")
        temp_label.config(text=f"{float(temp_text):.1f} °C")
        humidity_label.config(text=f"Humidity {float(humidity_text):.0f} %")
        status_label.config(text="Live", fg="green")

        history.append(float(temp_text))
        if len(history) > 60:
            history.pop(0)
        draw_graph()

    root.after(200, poll_serial)

poll_serial()
root.mainloop()