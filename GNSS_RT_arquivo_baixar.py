#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec 29 12:25:48 2026

@author: eak
"""

from numpy import *
import requests
import sys,os
from urllib.request import urlopen
from bs4 import BeautifulSoup
from datetime import datetime, timezone

utc_now = datetime.now(timezone.utc)
doy = utc_now.strftime("%j")
uth=utc_now.hour
print("Full UTC datetime:", utc_now,uth,doy)

# Reads the URL from the command line argument
#url = 'https://cddis.nasa.gov/archive/gps/data/highrate/2026/359/26o/02/'#sys.argv[1]
#url='https://cddis.nasa.gov/archive/gnss/data/hourly/2026/'+doy+'/'+str(uth-1)+'/'
#print (url)

def arquvo_baixar(url):
    
    response = requests.get(url,params={})
    soup = BeautifulSoup(response.text,'html.parser')
    #print (soup)
    fl=[]
    for tag in soup.find_all("a") :
        fn=str(tag.get('href'))
        print (fn)
        if char.find(fn,'.zip')>0 or char.find(fn,'.Z')>0 or char.find(fn,'.gz')>0:
            if strings.find(fn,'brft')>=0:
                print ('found the RINEX files',fn)
                fl.append(fn[:-1])
    
    out_dir='./CUTE_RINEX'
    os.makedirs(out_dir, exist_ok=True)#os.system('mkdir'+out_dir)
    
    for fn in fl:
        r = requests.get(url+fn)#,stream='True')#,auth=("esfhan.kherani@inpe.br", "Maryamfatima21$"))
        r.raise_for_status()
        #print ('READING:',next(r.iter_lines(decode_unicode=True), ""))
        with open(os.path.join(out_dir,fn), 'wb') as fd:
            for chunk in r.iter_content(chunk_size=1000):
                fd.write(chunk)
            print ('WRITING DATA in '+fn)
    fd.close()
    return 