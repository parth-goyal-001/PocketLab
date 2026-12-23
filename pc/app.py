import tkinter as tk
import serial

PORT = "COM3"
BAUD = 115200

ser = serial.Serial(PORT, BAUD, timeout=0)

root = tk.Tk()
root.title("PocketLab")
root.geometry("420x260")

title = tk.Label(root, text="PocketLab", font=("Segoe UI", 20, "bold"))
title.pack(pady=16)

temp_label = tk.Label(root, text="--.- °C", font=("Segoe UI", 36, "bold"))
temp_label.pack()

humidity_label = tk.Label(root, text="Humidity -- %", font=("Segoe UI", 16))
humidity_label.pack(pady=8)

status_label = tk.Label(root, text="Reading ka intezaar hai...", fg="gray")
status_label.pack(pady=8)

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

    root.after(200, poll_serial)

poll_serial()
root.mainloop()