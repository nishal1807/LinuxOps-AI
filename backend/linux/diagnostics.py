import os
import platform
import socket
import time

import psutil


def system_info():
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage(os.path.abspath(os.sep))
    return {
        "hostname": socket.gethostname(),
        "username": os.getenv("USER", "unknown"),
        "os": platform.platform(),
        "cpu_percent": psutil.cpu_percent(interval=0.1),
        "memory_percent": memory.percent,
        "memory_available": memory.available,
        "disk_percent": disk.percent,
        "disk_free": disk.free,
        "processes": len(psutil.pids()),
        "uptime_seconds": int(time.time() - psutil.boot_time()),
    }