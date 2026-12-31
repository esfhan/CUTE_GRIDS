#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec 29 16:48:09 2026

@author: eak
"""
import subprocess,sys
import time
from datetime import datetime
from GNSS_main import *

interval_seconds = 100
i=1
while True:
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"Executing task at {now}")
    #runs = 2  # Or use 'while True:' for infinite runs
    #for i in range(1, runs + 1):
    # Runs the script and waits for it to finish before starting the next
    #subprocess.run([sys.executable, "GNSS_main.py"], capture_output=True,check=True)
    f=gnss_main()
    
    end_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{end_time}] Finished run {i}\n")
    i=i+1
    if i==3:break
    time.sleep(interval_seconds)



# import schedule
# import time

# def task():
#     f=gnss_main()
#     print("Executing the script...")

# # Schedule the task to run every 5 minutes
# schedule.every(1).minutes.do(task)

# i=1
# # Run the scheduled tasks indefinitely
# while True:
#     schedule.run_pending()
#     i=i+1
#     if i==3:break
#     time.sleep(1)