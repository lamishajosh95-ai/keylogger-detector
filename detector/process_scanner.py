# detector/process_scanner.py
import psutil

def get_running_processes():
    """
    Returns a list of all running processes with basic info.
    """
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'exe', 'username']):
        try:
            processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return processes
