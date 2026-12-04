import serial
import time

#обработка картинки и сохранение данных в перемене message
message = ''
try:
    ser = serial.Serial(
        port='COM3',
        baudrate=9600,
        timeout=1
    )
    time.sleep(2)
    ser.write(message.encode('utf-8'))
    print(f"Sent: {message.strip()}")

except serial.SerialException as e:
    print(f"Error opening or communicating with serial port: {e}")

finally:
    if 'ser' in locals() and ser.is_open:
        ser.close()
        print("Serial port closed.")

print("End")