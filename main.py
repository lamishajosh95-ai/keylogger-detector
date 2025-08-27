# main.py
from detector.process_scanner import get_running_processes
from detector.heuristics import is_suspicious_process
from detector.report_generator import print_report

def main():
    print("Keylogger Detection Script Starting...\n")
    processes = get_running_processes()
    suspicious = [proc for proc in processes if is_suspicious_process(proc)]
    print_report(suspicious, len(processes))

if __name__ == "__main__":
    main()
