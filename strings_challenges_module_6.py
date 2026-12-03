def q(n):
    print(f"\n--- Q{n} ---")


# 1. Count Number of Kernel Panics and Oops
# Description: Given a string containing kernel logs, count how many times "kernel panic"
# and "Oops" appear (case-insensitive).
# Sample Input:
# log = """
# [12345.67] kernel panic - not syncing: Fatal exception
# [12345.89] Oops: 0002 [#1] SMP
# [12346.00] kernel panic - not syncing: Fatal exception
# [12346.13] Oops: 0003 [#2] SMP
# """
# Expected Output:
# Kernel panic count: 2
# Oops count: 2
q(1)
log = """
[12345.67] kernel panic - not syncing: Fatal exception
[12345.89] Oops: 0002 [#1] SMP
[12346.00] kernel panic - not syncing: Fatal exception
[12346.13] Oops: 0003 [#2] SMP
"""
print("Kernel panic count:", log.lower().count("kernel panic"))
print("Oops count:", log.lower().count("oops"))


# 2. Extract All Lines Containing WARNING With Timestamps
# Description: From a multiline log string, print all lines that include the word "WARNING"
# (case-insensitive), including their timestamps.
# Sample Input:
# log = """
# [100.123] INFO: Booting Linux
# [100.456] WARNING: Low memory detected
# [101.000] WARNING: CPU load high
# [101.555] INFO: Boot complete
# """
# Expected Output:
# [100.456] WARNING: Low memory detected
# [101.000] WARNING: CPU load high
q(2)
log = """
[100.123] INFO: Booting Linux
[100.456] WARNING: Low memory detected
[101.000] WARNING: CPU load high
[101.555] INFO: Boot complete
"""
for line in log.splitlines():
    if "warning" in line.lower():
        print(line)


# 3. Top 3 Most Frequent Error Keywords
# Description: Given a kernel log string, count the most frequent error keywords:
# "fail", "error", "timeout", "panic" (case-insensitive). Show the top 3 with their counts.
# Sample Input:
# log = """
# [1.11] ERROR: device failed to start
# [1.12] ERROR: timeout waiting for response
# [1.13] WARNING: low battery
# [1.14] PANIC: unrecoverable error
# [1.15] device fail detected
# [1.16] timeout on bus
# """
# Expected Output:
# error: 3
# fail: 2
# timeout: 2
q(3)
log = """
[1.11] ERROR: device failed to start
[1.12] ERROR: timeout waiting for response
[1.13] WARNING: low battery
[1.14] PANIC: unrecoverable error
[1.15] device fail detected
[1.16] timeout on bus
"""
keywords = ["fail", "error", "timeout", "panic"]
counts = {}
for word in keywords:
    counts[word] = log.lower().count(word)
top3 = sorted(counts.items(), key=lambda item: item[1], reverse=True)[:3]
for word, count in top3:
    print(f"{word}: {count}")


# 4. Print All Plug/Unplug USB Events
# Description: Print all lines that indicate a USB device was plugged in or unplugged
# (look for "USB disconnect" or "new full-speed USB device" in the log lines).
# Sample Input:
# log = """
# [22.1] usb 1-1: USB disconnect, device number 2
# [22.3] usb 1-1: new full-speed USB device number 3 using xhci_hcd
# [22.5] usb 2-1: reset high-speed USB device number 4 using ehci-pci
# """
# Expected Output:
# [22.1] usb 1-1: USB disconnect, device number 2
# [22.3] usb 1-1: new full-speed USB device number 3 using xhci_hcd
q(4)
log = """
[22.1] usb 1-1: USB disconnect, device number 2
[22.3] usb 1-1: new full-speed USB device number 3 using xhci_hcd
[22.5] usb 2-1: reset high-speed USB device number 4 using ehci-pci
"""
for line in log.splitlines():
    text = line.lower()
    if "usb disconnect" in text or "new full-speed usb device" in text:
        print(line)


# 5. Highlight All Error Lines and Show Context
# Description: For each line containing "error" (case-insensitive), print that line plus
# the previous and next line for context.
# Sample Input:
# log = """
# [10.00] Starting system
# [10.05] Initializing drivers
# [10.10] ERROR: Device not found
# [10.15] Trying next device
# [10.20] ERROR: Timeout waiting for response
# [10.25] Reboot recommended
# """
# Expected Output:
# [10.05] Initializing drivers
# [10.10] ERROR: Device not found
# [10.15] Trying next device
#
# [10.15] Trying next device
# [10.20] ERROR: Timeout waiting for response
# [10.25] Reboot recommended
q(5)
log = """
[10.00] Starting system
[10.05] Initializing drivers
[10.10] ERROR: Device not found
[10.15] Trying next device
[10.20] ERROR: Timeout waiting for response
[10.25] Reboot recommended
"""
lines = log.strip().splitlines()
for i in range(len(lines)):
    if "error" in lines[i].lower():
        if i > 0:
            print(lines[i - 1])
        print(lines[i])
        if i < len(lines) - 1:
            print(lines[i + 1])
        print()
        