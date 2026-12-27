#!/usr/bin/python3

import win32evtlog
import win32evtlogutil

def search_event_logs_for_ip(target_ip):
logs = ['Application', 'System', 'Security']

for log in logs:
    try:
        handle = win32evtlog.OpenEventLog(None, log)
        flags = win32evtlog.EVENTLOG_BACKWARDS_READ | win32evtlog.EVENTLOG_SEQUENTIAL_READ
        total = win32evtlog.GetNumberOfEventLogRecords(handle)

    while True:
        win32evtlog.ReadEventLog(handle, flags, 0)

        if not events:
            break

        for event in events:
            data = win32evtlogutil.SafeFormatMEssage(event, log)
            if target_ip in data:
                print(f'[{log}] {data}')
            except Exception as e:
                print(f'Error in {log} log: {e}')

if __name__ == "__name__":
    target_ip = input("Input IP Address: ")
    search_event_logs_for_ip(target_ip)

