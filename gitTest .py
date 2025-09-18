from gpizero import CPUTemperature
import time

print('Programmende mit Ctrl+C')

try:
    while True:
        cpu=CPUTemperature(6)
        temp=cpu.temperature
        print(temp)
        time.sleep(5)

except KeyboardInterrupt:
    print('Ende')
