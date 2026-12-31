#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Dec 31 08:46:56 2026

@author: eak
"""
import os
from pylab import *
from goes2go import GOES
from goes2go.data import goes_latest,goes_timerange
from datetime import datetime, timezone,timedelta
import xarray as xr

def relampago_main():
    uth=datetime.utcnow().replace(microsecond = 0)
    
    out_dir='./CUTE_RELAMPAGO'
    os.makedirs(out_dir, exist_ok=True)
    #g = goes_latest(satellite="goes18", product="GLM", return_as="filelist",save_dir=out_dir)
    g = goes_timerange(start=uth-timedelta(hours=1),end=uth,satellite="goes18", product="GLM", return_as="filelist",save_dir=out_dir)
    
    lats, lons, energies = [], [], []
    
    for filepath in g['file']:
        with xr.open_dataset('/home/eak/ACADEMIA/RT_GNSS/CUTE_RELAMPAGO/'+filepath) as ds:
            lats.extend(ds["flash_lat"].values)
            lons.extend(ds["flash_lon"].values)
            energies.extend(ds["flash_energy"].values)
    
    print(f"Total flashes in 10 minutes: {len(lats)}")
    figure(3,(12,12))
    plot(lons,lats,'o')
    draw()
    pause(0.1)
    show()

#G = GOES(satellite=18, product="GLM-L2-LCFA", domain='C')
# ds = G.latest()
# flash_lat = ds["flash_lat"].values
# flash_lon = ds["flash_lon"].values
# flash_energy = ds["flash_energy"].values

# figure(1,(12,12))
# plot(flash_lat,flash_lon,'o')

# df=G.timerange(start=uth-timedelta(hours=1),end=uth)
# lats, lons, energies = [], [], []

# for filepath in df["file"]:
#     with xr.open_dataset('/home/eak/data/'+filepath) as ds:
#         lats.extend(ds["flash_lat"].values)
#         lons.extend(ds["flash_lon"].values)
#         energies.extend(ds["flash_energy"].values)

# print(f"Total flashes in 10 minutes: {len(lats)}")
# figure(2,(12,12))
# plot(lons,lats,'o')



#df=G.df(start=uth-timedelta(hours=1),end=uth)
#from send2trash import send2trash
#send2trash('/home/eak/data/')
