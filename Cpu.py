import psutil
import time

THRESHOLD = 80  

print('Monitoring CPU usage')

try:
    while True:
        usage = psutil.cpu_percent(interval=1)

        if usage > THRESHOLD:
            print(f"Alert! CPU usage threshold breach: {usage}%")


except KeyboardInterrupt:
    print('Monitoring stopped by user')

