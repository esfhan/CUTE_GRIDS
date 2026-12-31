#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Dec 27 14:55:27 2026

@author: eak
"""
from pylab import *
from numpy import *
import georinex as gr
import pymap3d as pm
from GNSS_extra import *
from GNSS_kepler import *
from GNSS_ipp import *
from GNSS_calc_tec_snr import *
#import gzip,subprocess,os

lon_ep=-44;lat_ep=-20
plot_data=[]
#%%
def obs_rinex_to_tec_snr(fnc,fnn,bhr,ehr):
    info = gr.rinexinfo(fnc)
    #print ('OBSERVATION RINEX INFO',info)
    hdr = gr.rinexheader(fnc)
    
    sta_name=hdr['MARKER NAME']
    btime=hdr['TIME OF FIRST OBS'].split()
    #etime=hdr['TIME OF LAST OBS'].split()
    print (sta_name,btime)
    b_str=btime[0]+'-'+btime[1]+'-'+btime[2]+'T'+bhr#'00:00'
    e_str=btime[0]+'-'+btime[1]+'-'+btime[2]+'T'+ehr#'23:50'
    
    try:
        obs = gr.load(fnc,tlim=(b_str,e_str))#,tlim=('2021-12-11T12:00', '2021-12-11T16:00'))
    except Exception as e:
        print(f"Error al cargar el archivo RINEX: {e}")
        return None
    obs=obs.dropna(how='all',dim='time')
    #print (obs.data_vars['L1'].values)
    #print (obs.sv.to_index())
    
    if int(info['version'])<3:
         obs_ty=hdr.get('# / TYPES OF OBSERV')
    if int(info['version'])==3:
         obs_ty=hdr.get('fields')
    try:
        dto=float(hdr.get('INTERVAL'));n_skip=int(1*dto/dto)
    except:
        dto=15;n_skip=int(1*dto/dto)
    sat_o = obs['sv'].values
    times = obs.time
    
    if len(times)==0:
    	return None
    ts = gr.to_datetime(obs.time)
    tis=3600*ts[0].hour+60*ts[0].minute+ts[0].second
    tfs=3600*ts[-1].hour+60*ts[-1].minute+ts[-1].second
    ts_h=linspace(tis/3600.,tfs/3600.,len(ts))
    
    ti=utctoweekseconds(datetime.datetime.strptime(str(ts[0]),"%Y-%m-%d %H:%M:%S"),18)[2]
    tf=utctoweekseconds(datetime.datetime.strptime(str(ts[-1]),"%Y-%m-%d %H:%M:%S"),18)[2]
    
    #utc=datetime.datetime(ts[0].year,ts[0].month,ts[0].day,ts[0].hour,ts[0].minute,ts[0].second)
    #tig=gal_utctoweekseconds(utc, 0)[1]print(ts[0].year,ts[0].month,ts[0].day,ts[0].hour,ts[0].minute,ts[0].second)
    
    #x_r,y_r,z_r=hdr['APPROX POSITION XYZ'].split() 
    #lat_r=arctan2(float(z_r),sqrt(float(x_r)**2.+float(y_r)**2.));lon_r=2*pi+arctan2(float(y_r),float(x_r)) 
    
    x_r,y_r,z_r=obs.position
    lat_r=arctan2(z_r,sqrt(x_r**2.+y_r**2.));lon_r=2*pi+arctan2(y_r,x_r)
    
    lat_rec, lon_rec, h_rec =obs.position_geodetic
    lat_r=radians(lat_rec);lon_r=radians(lon_rec+360)
    
    sat_n,x,y,z,t=kepler_orbit_all(fnn,ti,tf, n_skip*dto,int(len(times)/n_skip),ts_h)
    
    common_vals, idx_o, idx_n = np.intersect1d(sat_o, sat_n, return_indices=True)
    t_n=t[idx_n,:]
    
    lat_ipp,lon_ipp,el_angle=ipp_traj_all(x[idx_n,:],y[idx_n,:],z[idx_n,:],x_r,y_r,z_r,lon_r,lat_r)
    
    # sat_gps = sat_o[char.startswith(sat_o[idx_o[:]], 'G')];
    tec,snr1,snr2=tec_snr_calc_all(idx_o,info,obs,sat_o[idx_o],obs_ty)[::n_skip]        
          
    return degrees(lon_r),degrees(lat_r),t_n,sat_o[idx_o],sat_n[idx_n],lon_ipp,lat_ipp,el_angle,tec,snr1#plot_data#times, tec, prn, lon_ipp, lat_ipp, lon_r, lat_r, satellites, x, y, z#,el, az

#in1=input('All satellites together: (yes/no): ').lower()
#if in1=='yes':
#     common_vals, idx_o, idx_n = np.intersect1d(sat_o, sat_n, return_indices=True)
#    t_n=t[idx_n,:]
 
#    lat_ipp,lon_ipp,el_angle=ipp_traj_all(x[idx_n,:],y[idx_n,:],z[idx_n,:],x_r,y_r,z_r,lon_r,lat_r)
 
    # sat_gps = sat_o[char.startswith(sat_o[idx_o[:]], 'G')];
#    tec,snr1,snr2=tec_snr_calc_all(idx_o,info,obs,sat_o[idx_o],obs_ty)[::n_skip]
     
 # else:
 #     for i_so in range (len(sat_o)):
         
 #         i0=np.char.find(sat_n,sat_o[i_so])
 #         i_ss=abs(i0-0).argmin()
         
 #         if sat_n[i_ss]!=sat_o[i_so]:
 #             print('PRN NOT FOUND=',sat_n[i_ss],sat_o[i_so])
 #             continue
 #         print('PRN FOUND=',sat_n[i_ss],sat_o[i_so])
         
         
 #         #%%
         
 #         f=ipp_traj(x[i_ss,:],y[i_ss,:],z[i_ss,:],x_r,y_r,z_r,lon_r,lat_r)
 #         lat_ipp=degrees(f[0]);lon_ipp=degrees(f[1]);el_angle=degrees(f[2])
         
 #         #%%
        
 #         tec,snr1,snr2=tec_snr_calc(i_so,info,obs,sat_o,obs_ty)[::n_skip]
         
 #         if len(tec[tec==0])>len(ts)/4.:
 #             print ('MEASUREMENTS NOT AVAIL')
 #             continue
         
 #         #%%
 #         lon0=degrees(lon_r);lat0=degrees(lat_r)
 #         dlon=lon_ipp-lon0;dlat=lat_ipp-lat0
 #         dl=sqrt(dlon**2+dlat**2.)
         
 #         elmx=30;
 #         lon_ip=lon_ipp[abs(dl)<(90-abs(el_angle))/8]#[logical_and(abs(dl)<elmx/2,abs(el_angle)>elmx)]
 #         lat_ip=lat_ipp[abs(dl)<(90-abs(el_angle))/8]#[logical_and(abs(dl)<elmx/2,abs(el_angle)>elmx)]
 #         t_ip=linspace(ts_h[0],ts_h[-1],len(el_angle))[abs(dl)<(90-abs(el_angle))/8]#[logical_and(abs(dl)<elmx/2,abs(el_angle)>elmx)]
 #         tec_ip=tec[0:][abs(dl)<(90-abs(el_angle))/8]#[logical_and(abs(dl)<elmx/2,abs(el_angle)>elmx)]
 #         tecn=tec_ip[abs(tec_ip)>0];tn=t_ip[abs(tec_ip)>0]
 #         sn_ip=snr1[abs(dl)<(90-abs(el_angle))/8]
 #         ds_ep=sqrt((abs(abs(lon_ep)-abs(lon_ip.mean()-360)))**2.+(abs(abs(lat_ep)-abs(lat_ip.mean())))**2.)
 
 #         if ds_ep<700 and len(tn)>3*240 :
 #             I_av=convolve(sn_ip,ones((4,))/4,mode='same')
 #             I2=sn_ip**2
 #             I2_av=convolve(I2,ones((4,))/4,mode='same')
 #             s4=(I2_av-I_av**2.)/I_av**2.
 #             s4=s4/nanmax(s4)
         
 #             I_av=convolve(tecn,ones((40,))/40,mode='same')
 #             I2=tecn**2
 #             I2_av=convolve(I2,ones((40,))/40,mode='same')
 #             roti=(I2_av-I_av**2.)/I_av**2.
 #             roti=roti/nanmax(roti)
         
 #             figure(1,(12,12))
 #             plot(lon_ip-360,lat_ip,'o',markersize=2)
 #             plot(lon0-360,lat0,'ks',markersize=7)
 #             plot(lon_ep,lat_ep,'b*',markersize=10)  
 #             text(lon_ip[0]-360,lat_ip[0],sat_o[i_so])
 #             text(lon_ep,lat_ep,sta_name)
         
 #             figure(2,(12,12))
 #             plot(tn,tecn,'o',markersize=2)
 #             xlim(ts_h[0]-0.5,ts_h[-1]+0.5)#
             
 #             figure(3,(12,12))
 #             for imode in range (1,2):
 #             	nmode=58#int(len(tn)/(4*imode))
 #             	win=ones((nmode,))/nmode
 #             	nmode=28#int(len(tn)/(8*imode))
 #             	win0=ones((nmode,))/nmode
 #             	dtec=convolve(tecn,win0,mode='same')-convolve(tecn,win,mode='same')
 #             	subplot(111)
 #             	scatter(tn,dtec,c=10*dtec,s=5*abs(dtec),marker='o',vmax=5,vmin=-5,cmap=cm.seismic)
 #             	axis((ts_h[0]+0.5,ts_h[-1]-0.5,0,1000))
             
 #             figure(4,(12,12))
 #             subplot(121)
 #             plot(t_ip,s4,'o',markersize=2)
 #             xlim(ts_h[0]-0.5,ts_h[-1]+0.5)#
 #             subplot(122)
 #             plot(tn,roti,'o',markersize=2)
 #             xlim(ts_h[0]-0.5,ts_h[-1]+0.5)#
             
             
 #             draw()
 #             i1=abs(tn-13.5).argmin();i2=abs(tn-16.).argmin()
 #             if (i2-i1)==int(2.5*60*4):plot_data.append([ds_ep+0*tn[i1:i2],tn[i1:i2],tec[i1:i2]])