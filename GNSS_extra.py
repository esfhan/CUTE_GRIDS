#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Dec 27 08:31:36 2026

@author: eak
"""
import numpy as np
import gzip
import subprocess
import os
import datetime
import juliandate as jd
import gpsdatetime as gt

def decompress_file(fnc):
    if fnc.endswith('.gz'):
        fn = fnc[:-3]
        # with gzip.open(fnc, 'rb') as f_in, open(fn, 'wb') as f_out:
        #     f_out.write(f_in.read())
        subprocess.run(['gunzip', fnc])
        return fn
    elif fnc.endswith('.Z'):
        fn = fnc[:-2]
        subprocess.run(['uncompress', fnc])
        return fn
    elif fnc.endswith('.zip'):
        fn = fnc[:-4]
        subprocess.run(['unzip', fnc])
        return fn
    return fnc

#%%
def utctoweekseconds(utc,leapseconds):
    """ Returns the GPS week, the GPS day, and the seconds 
            and microseconds since the beginning of the GPS week """
    import datetime, calendar
    datetimeformat = "%Y-%m-%d %H:%M:%S"
    epoch = datetime.datetime.strptime("1980-01-06 00:00:00",datetimeformat)
    tdiff = utc -epoch  + datetime.timedelta(seconds=leapseconds)
    gpsweek = tdiff.days // 7 
    gpsdays = tdiff.days - 7*gpsweek         
    gpsseconds = tdiff.seconds + 86400 * (tdiff.days -7*gpsweek) 
    return (gpsweek,gpsdays,gpsseconds,tdiff.microseconds)

#%%
def gal_utctoweekseconds(utc,leapseconds):
    from datetime import datetime, timezone, timedelta

    # Data UTC de exemplo
    utc_time = utc
    gps_epoch = datetime(1980, 1, 6, 0, 0, 0)#, tzinfo=timezone.utc)
    gps_epoch = datetime(1999, 8, 22, 0, 0, 0)
    # Offset atual do GPS em relação ao UTC (18 segundos)
    leap_seconds = 18
    
    # Converter UTC para tempo GPS
    gps_time = utc_time + timedelta(seconds=leap_seconds)
    delta = gps_time - gps_epoch
    
    total_seconds = int(delta.total_seconds())
    gps_week = total_seconds // 604800
    gps_seconds_of_week = total_seconds % 604800
    
    print(f"GPS Week: {gps_week}")
    print(f"Seconds of Week: {gps_seconds_of_week}")
    return (gps_week,gps_seconds_of_week)
