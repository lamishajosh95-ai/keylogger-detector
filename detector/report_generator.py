# detector/report_generator.py
from colorama import Fore, Style

def print_report(suspicious, total):
    print(f"\n{Fore.YELLOW} Scanned {total} processes.")
    if suspicious:
        print(f"{Fore.RED}Suspicious Processes Detected:")
        for proc in suspicious:
            print(f"{Fore.RED}- {proc['name']} (PID: {proc['pid']}) | Path: {proc.get('exe', 'N/A')}")
    else:
        print(f"{Fore.GREEN}✅ No suspicious processes found.")
    print(Style.RESET_ALL)
