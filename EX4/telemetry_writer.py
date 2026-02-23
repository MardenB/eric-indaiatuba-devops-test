import time

f = open("/var/app_data/telemetry.log", "w")

while True:
    try:
        f.write("A" * 1024 * 1024)
        f.flush()
        time.sleep(0.1)
    except OSError:
        # Disk is full, but we must stay alive and NOT close the file descriptor.
        time.sleep(1)
