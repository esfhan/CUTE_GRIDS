#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Dec 31 05:11:32 2026

@author: eak
"""

from SEIS_CUTE import *
from GNSS_CUTE import *
from FLASH_CUTE import *

# fseis=seis_cut()
# fgnss=gnss_main()

import time
from datetime import datetime, timezone

def my_task():
    now_utc = datetime.now(timezone.utc)
    fseis=seis_main()
    print ('EXECUTING SEISMIC script')
    fflash=relampago_main()
    print ('EXECUTING FLASH script')
    fgnss=gnss_main()
    print ('EXECUTING GNSS script')
    print(f"Task executed at {now_utc.strftime('%Y-%m-%d %H:%M:%S')} UTC")

def run_on_utc_hour():
    while True:
        my_task()
        now = datetime.now(timezone.utc)
        # Calculate seconds remaining until the start of the next UTC hour
        seconds_until_next_hour = 2*60+3600 - (now.minute * 60 + now.second + now.microsecond / 1_000_000)
        time.sleep(seconds_until_next_hour)

if __name__ == "__main__":
    run_on_utc_hour()
