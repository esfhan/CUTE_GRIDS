#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Dec 27 08:37:15 2026

@author: eak
"""

from numpy import *
import georinex as gr
import datetime
import juliandate as jd
import gpsdatetime as gt

#%%
def sat_ephimeries(fnn):
    fn=fnn#'/home/eak/ACADEMIA/GNSS_NOVO/TEC/ELKO00USA_R_20182100000_01D_MN.rnx'
    #fn='salu3451.21n'
    info = gr.rinexinfo(fn)
    print ('NAVIGATION RINEX',info)
    nav_data=gr.load(fn)
    
    satellites = nav_data.sv.values#[18:19]
    #print (satellites)
    
    eph_name = [
        'Toe', 'SVclockBias', 'sqrtA', 'Eccentricity', 'M0', 'DeltaN',
        'Io', 'IDOT', 'omega', 'Omega0', 'OmegaDot', 'Crs', 'Crc', 'Cus',
        'Cuc','Cic', 'Cis'
    ]
    
    eph_all=[]
    
    for i, sv_id in enumerate(satellites):
        sv_data= nav_data.sel(sv=sv_id).dropna(how='all', dim='time')
        param_nav = {param: sv_data[param].values[0] for param in eph_name}
        a=array([param_nav[param] for param in eph_name])
        if ~isnan(sum(a)) ==0:continue
        eph_all.append([param_nav[param] for param in eph_name])
    return satellites[0:len(eph_all)],eph_name,eph_all

#%%
def kepler_orbit_all(fnn,ti,tf,dt,nt,ts_h):
    t=linspace(ti,tf+dt,nt)
    
    satellites,eph_name,eph_all=sat_ephimeries(fnn)
    
    eph_all=array(eph_all)
    
    t_oe = eph_all[:,eph_name.index("Toe")]
    a_s = eph_all[:,eph_name.index("sqrtA")] ** 2
    e_s = eph_all[:,eph_name.index('Eccentricity')]
    m_o = eph_all[:,eph_name.index('M0')]
    delta_n = eph_all[:,eph_name.index('DeltaN')]
    omega_dot = eph_all[:,eph_name.index('OmegaDot')]
    omega = eph_all[:,eph_name.index('omega')]
    omega_0 = eph_all[:,eph_name.index('Omega0')]
    idot = eph_all[:,eph_name.index('IDOT')]
    io = eph_all[:,eph_name.index('Io')]
    crs = eph_all[:,eph_name.index('Crs')]
    crc = eph_all[:,eph_name.index('Crc')]
    cus = eph_all[:,eph_name.index('Cus')]
    cuc = eph_all[:,eph_name.index('Cuc')]
    cic = eph_all[:,eph_name.index('Cic')]
    cis = eph_all[:,eph_name.index('Cis')]
    
    ns=len(t_oe)
    x=zeros((ns,nt));y=zeros((ns,nt));z=zeros((ns,nt));t2=zeros((ns,nt))
        
    mu_ea=3.986005e+14 #m³/s²
    Omega_dot_ea=7.2921151467e-05 #rad/s
    for i_t in range(nt):
        delta_t=t[i_t]-t_oe
        
        delta_t[delta_t>302400]=delta_t[delta_t>302400]-2*302400
        delta_t[delta_t<-302400]=delta_t[delta_t<-302400]+2*302400
        
        n0=sqrt(mu_ea/a_s**3.)
        m = m_o + (n0 + delta_n)*delta_t #Mean anomaly
        
        cap_g = m#m + (e_s - e_s**3./8 + e_s**5/192 - e_s **7./ 9216.) * np.sin(m) #Eccentric anomaly
        for iter in range (11):
            cap_e=m+e_s*sin(cap_g)
            cap_g=cap_e
        angle_nu = arctan2(sqrt(1 - e_s ** 2) * sin(cap_e), cos(cap_e) - e_s) #Tru anomaly
        phi = omega + angle_nu
            
        delta_r = crs * sin(2 * phi) + crc * cos(2 * phi)
        delta_u = cus * sin(2 * phi) + cuc*cos(2.*phi)
        delta_i = cis * sin(2 * phi) + cic * cos(2 * phi)

        phi =phi+ delta_u        
        angle_inc =io + idot * delta_t+ delta_i
        angle_long = omega_0 + omega_dot * delta_t - Omega_dot_ea * t[i_t] 
        
        r = a_s * (1 - e_s*cos(cap_e)) + delta_r
        x_op = r * cos(phi)
        y_op = r * sin(phi)

        x[:, i_t] = x_op * cos(angle_long) - y_op * cos(angle_inc) * sin(angle_long)
        y[:, i_t] = x_op * sin(angle_long) + y_op * cos(angle_inc) * cos(angle_long)
        z[:, i_t] = y_op * sin(angle_inc)
        t2[:,i_t]=ts_h[i_t]
     
    # figure (11,(12,12))
    # plot(np.arctan2(y,x),np.arcsin(z/sqrt(x*x+y*y+z*z)),'o')
    return (satellites,x,y,z,t2)