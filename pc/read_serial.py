import serial

PORT = "COM3"
BAUD = 115200

ser = serial.Serial(PORT, BAUD, timeout=2)
print(f"{PORT} khul gaya, reading ka intezaar hai...")

while True:
    line = ser.readline().decode(errors="ignore").strip()

    if line == "ERR,DHT":
        print("Sensor se reading nahi mili")
        continue

    if not line.startswith("DATA,"):
        continue

    _, temp_text, humidity_text = line.split(",")
    temperature = float(temp_text)
    humidity = float(humidity_text)

    print(f"Temp = {temperature} C | Humidity = {humidity} %")