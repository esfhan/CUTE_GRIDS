#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec 30 18:54:47 2026

@author: eak
"""
#%%
#
#Himalayan Frontal Thrust (HFT)	India / Nepal / Tibet	IC.LSA / II.NIL	Lhasa, Tibet / Nilore, Pakistan
#San Andreas Fault System	California, USA	II.PFO / CI.PAS	Piñon Flat / Pasadena, California
#Japan & Kuril-Kamchatka Trenches	Japan / Far East Russia	IU.MAJO / II.ERM / IU.PET	Matsushiro & Erimo, Japan / Petropavlovsk, Russia
#Aleutian Megathrust	Alaska, USA	II.KDAK / IU.COLA	Kodiak Island / College, Alaska
#Peru–Chile Trench (Nazca Subduction)	Chile / Peru	IU.LCO / II.NNA	Las Campanas, Chile / Ñaña, Peru
#Sunda Megathrust & Great Sumatran Fault	Indonesia / Indian Ocean	II.COCO / II.KAPI	Cocos (Keeling) Islands / Sulawesi, Indonesia
#North & East Anatolian Faults	Turkey / Caucasus	IU.ANTO / II.KIV	Ankara, Turkey / Kislovodsk, Russia
#Alpine Fault & Kermadec Trench	New Zealand / South Pacific	IU.SNZO / II.MSVF	South Karori, New Zealand / Monasavu, Fiji
#Middle America Trench	Mexico / Central America	CU.TGUH / II.JTS	Tegucigalpa, Honduras / Las Juntas, Costa Rica

#%%
from pylab import *
from numpy import *
from obspy import UTCDateTime
from obspy.clients.fdsn import Client

from PyQt5.QtWidgets import QApplication, QInputDialog, QWidget
def gui_raw_input(prompt1="Enter value:", title1="Input"):#,prompt2="Enter value:", title2="Input"):
    #text, ok = QInputDialog.getText(None, title, prompt)
    text1, ok= QInputDialog.getItem(None, title1, prompt1,['IC.LSA','II.NILhasa',\
                                                           'II.PFO','CI.PAS',\
                                                           'IU.MAJO','II.ERM','IU.PET',\
                                                           'II.KDAK','IU.COLA',\
                                                               'IU.LCO','II.NNA',\
                                                                   'II.COCO','II.KAPI',\
                                                               'IU.ANTO','II.KIV',\
                                                                   'IU.SNZO','II.MSVF',\
                                                                       'CU.TGUH','II.JTST',\
                                                                   'IU.RCBR','IU.POHA'])
    #text2, ok= QInputDialog.getItem(None, title2, prompt2,['esfhan','alam', 'kherani'])
    if ok:
        return text1#,text2
    return None  

NW_sta_name = gui_raw_input("GSN_NW", "GSN_Prompt")#,"sta_input", "STA_Prompt",)
NW=NW_sta_name.split('.')[0];sta_name=NW_sta_name.split('.')[1]

def seis_main():
    client = Client("IRIS")  # or another FDSN provider supporting recent data
    end = UTCDateTime() - 60  # small buffer for server availability
    start = end - 60 * 60
    st = client.get_waveforms(NW, sta_name, "*", "LHZ", start, end,attach_response=True)
    st1=st.copy()
    pre_filt = (0.001, 0.002, 30, 35)
    st.remove_response(output='VEL', pre_filt=pre_filt)
    vel=st[0].data;nt=len(vel)
    st1.remove_response(output='DISP', pre_filt=pre_filt)
    disp=st1[0].data;
    time=linspace(start.hour,end.hour,nt)
    figure(2,(12,12))
    subplot(211)
    plot(time,disp)
    xlim(0,24)
    subplot(212)
    plot(time,vel)
    xlim(0,24)
    draw()
    pause(0.1)
    show()

#%%
#st.write(f"window_{start.strftime('%Y%m%dT%H%M%S')}.mseed", format="MSEED")
# st.write('example.mseed',format='MSEED')
# from obspy import read
# st_rd = read("example.mseed", format="MSEED")  # format is optional; auto-detected
# print(st_rd)
# tr = st_rd[0]          # first Trace
# print(tr.stats)     # channel, start/end time, sampling rate, npts
# print(tr.stats.mseed)  # MiniSEED-specific header info (encoding, record_length, etc.)
# data = tr.data      # NumPy array of samples
# st_rd.plot()           # quick waveform check (shows gaps/overlaps)
#%%
# from obspy import Stream
# from obspy.clients.seedlink import EasySeedLinkClient


# class LiveSaver(EasySeedLinkClient):
#     def __init__(self, server_url, output_path="live.mseed", flush_every=50):
#         super().__init__(server_url)
#         self.buffer = Stream()
#         self.output_path = output_path
#         self.flush_every = flush_every
#         self.count = 0

#     def on_data(self, trace):
#         self.buffer += trace
#         self.count += 1
#         if self.count >= self.flush_every:
#             self.buffer.write(self.output_path, format="MSEED")
#             self.buffer.clear()
#             self.count = 0


# client = LiveSaver("geofon.gfz-potsdam.de:18000")
# client.select_stream("GE", "APE", "BHZ")
# client.run()
#%%
# from obspy.clients.fdsn import Client
# client = Client("EARTHSCOPE")
# from obspy.clients.fdsn.header import URL_MAPPINGS
# for key in sorted(URL_MAPPINGS.keys()):
#     print("{0:<11} {1}".format(key,  URL_MAPPINGS[key]))

# from obspy import UTCDateTime
# t = UTCDateTime("2010-02-27T06:45:00.000")
# st = client.get_waveforms("IU", "ANMO", "00", "LHZ", t, t + 60 * 60)
# st.plot()

# starttime = UTCDateTime("2026-12-29")
# endtime = UTCDateTime("2026-12-30")
# inventory = client.get_stations(network="IU", station="A*",
#                                 starttime=starttime,
#                                 endtime=endtime)
# print(inventory)


# client = Client("ISC")
# cat = client.get_events(starttime=starttime, endtime=endtime,
#                         minmagnitude=5)
# print(cat)

# from obspy.clients.fdsn import RoutingClient
# client = RoutingClient("earthscope-federator")
# print(type(client))

# st = client.get_waveforms(
#     channel="LHZ", starttime=UTCDateTime(2026, 12, 29),
#     endtime=UTCDateTime(2026, 12, 29, 0, 5), latitude=10,
#     longitude=10, maxradius=25)
# print (st)

# inv = client.get_stations(
#     channel="LHZ", starttime=UTCDateTime(2026, 12, 29),
#     endtime=UTCDateTime(2026, 12, 29, 0, 5), latitude=10,
#     level="channel", longitude=10, maxradius=25)
# print(inv)

