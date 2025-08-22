import platform
import socket
import psutil
import os
import getpass

def get_system_info():
    info = {}

    # Basic system info
    info["User"] = getpass.getuser()
    info["Computer Name"] = socket.gethostname()
    info["OS"] = platform.system()
    info["OS Version"] = platform.version()
    info["Release"] = platform.release()
    info["Architecture"] = platform.machine()
    info["Processor"] = platform.processor()

    # Network info
    try:
        info["Local IP"] = socket.gethostbyname(socket.gethostname())
    except:
        info["Local IP"] = "N/A"

    # CPU & RAM
    info["CPU Cores"] = psutil.cpu_count(logical=True)
    info["CPU Usage (%)"] = psutil.cpu_percent(interval=1)
    info["RAM Total (GB)"] = round(psutil.virtual_memory().total / (1024**3), 2)
    info["RAM Available (GB)"] = round(psutil.virtual_memory().available / (1024**3), 2)

    # Disk info
    disk = psutil.disk_usage('/')
    info["Disk Total (GB)"] = round(disk.total / (1024**3), 2)
    info["Disk Used (GB)"] = round(disk.used / (1024**3), 2)
    info["Disk Free (GB)"] = round(disk.free / (1024**3), 2)

    return info

if __name__ == "__main__":
    data = get_system_info()
    print("\n===== System Information =====")
    for key, value in data.items():
        print(f"{key}: {value}")
