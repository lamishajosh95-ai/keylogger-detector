# detector/heuristics.py
import re

SUSPICIOUS_KEYWORDS = ['keylog', 'hook', 'keyboard', 'input']

def is_suspicious_process(proc_info):
    """
    Applies basic heuristics to detect suspicious processes.
    """
    name = proc_info.get('name', '').lower()
    exe = str(proc_info.get('exe', '')).lower()

    for keyword in SUSPICIOUS_KEYWORDS:
        if keyword in name or keyword in exe:
            return True

    # Regex for suspicious file paths (optional)
    if re.search(r'(temp|appdata|system32)', exe):
        return True

    return False
