#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Dec 27 08:49:22 2026

@author: eak
"""
from numpy import *
import georinex as gr

#%%
def ipp_traj(sat_x,sat_y,sat_z,obs_x,obs_y,obs_z,lon_r,lat_r):
    r_e = 6.37e+03;h=250.;
    
    obs_x /= 1000;obs_y /= 1000;obs_z /= 1000
    sat_x /= 1000;sat_y /= 1000;sat_z /= 1000
    
    dx = (sat_x - obs_x)
    dy = (sat_y - obs_y)
    dz = (sat_z - obs_z)

    dxdy = (sat_x * obs_y - sat_y * obs_x)
    dxdz = (sat_x * obs_z - sat_z * obs_x)
    
    arg_1 = pow((dy * dxdy + dz * dxdz), 2)
    arg_2 = pow(dx, 2) + pow(dy, 2) + pow(dz, 2)
    arg_3 = pow(dxdy, 2) + pow(dxdz, 2) - pow(dx, 2) * pow(h, 2)
    arg_4 = pow(dy, 2) + pow(dz, 2) + pow(dx, 2)

    factor = sqrt(abs(arg_1 - arg_2 * arg_3))
    
    sub_ion_x = (-1 * (dy * dxdy + 
                       dz * dxdz) - factor) / arg_4
    
    sub_ion_y = (dy * sub_ion_x + dxdy) / dx
    sub_ion_z = (dz * sub_ion_x + dxdz) / dx
    
    meridional = (-cos(lon_r) * sin(lat_r) * dx - 
                  sin(lon_r) * sin(lat_r) * dy + 
                  cos(lat_r) * dz)

    zonal = - sin(lon_r) * dx + cos(lon_r) * dy

    vertical = (cos(lon_r) * cos(lat_r) * dx + 
                sin(lon_r) * cos(lat_r) * dy + 
                sin(lat_r) * dz)
    
    
    arg_1 = pow(cos(lon_r) * cos(lat_r), 2)
    arg_2 = pow(sin(lon_r) * cos(lat_r), 2)
    arg_3 = pow(sin(lat_r), 2)
    vertical_norm = sqrt(arg_1 + arg_2 + arg_3)
    r = sqrt(pow(dx, 2) + pow(dy, 2) + pow(dz, 2))

    zangle=arccos(vertical / (r * vertical_norm))
    
    el_angle=((pi / 2.0) - zangle) #/ (pi/180.)  
    az_angle = arctan2(zonal, meridional)
    az_angle[az_angle<0]=az_angle[az_angle<0]+2.*pi
    # if az_angle < 0:
    #     az_angle += 2.0 * pi 
    
    el = el_angle #* (pi/180.)
    Re = 6.371e+03
    zangle_ion=((pi / 2.0) - el - arcsin((r_e / (r_e + h)) * cos(el)))

    lat_ipp = arcsin(sin(lat_r) * cos(zangle_ion) + cos(lat_r) * 
                       sin(zangle_ion) * cos(az_angle))

    lon_ipp = lon_r + arcsin((sin(zangle_ion) * sin(az_angle)) / 
                             (cos(lat_ipp)))
    return  (lat_ipp,lon_ipp,el)

#%%
def ipp_traj_all(sat_x,sat_y,sat_z,obs_x,obs_y,obs_z,lon_r,lat_r):
    r_e = 6.37e+03;h=250.;
    
    obs_x /= 1000;obs_y /= 1000;obs_z /= 1000
    sat_x /= 1000;sat_y /= 1000;sat_z /= 1000
    
    dx = (sat_x - obs_x)
    dy = (sat_y - obs_y)
    dz = (sat_z - obs_z)

    dxdy = (sat_x * obs_y - sat_y * obs_x)
    dxdz = (sat_x * obs_z - sat_z * obs_x)
    
    arg_1 = pow((dy * dxdy + dz * dxdz), 2)
    arg_2 = pow(dx, 2) + pow(dy, 2) + pow(dz, 2)
    arg_3 = pow(dxdy, 2) + pow(dxdz, 2) - pow(dx, 2) * pow(h, 2)
    arg_4 = pow(dy, 2) + pow(dz, 2) + pow(dx, 2)

    factor = sqrt(abs(arg_1 - arg_2 * arg_3))
    
    sub_ion_x = (-1 * (dy * dxdy + 
                       dz * dxdz) - factor) / arg_4
    
    sub_ion_y = (dy * sub_ion_x + dxdy) / dx
    sub_ion_z = (dz * sub_ion_x + dxdz) / dx
    
    meridional = (-cos(lon_r) * sin(lat_r) * dx - 
                  sin(lon_r) * sin(lat_r) * dy + 
                  cos(lat_r) * dz)

    zonal = - sin(lon_r) * dx + cos(lon_r) * dy

    vertical = (cos(lon_r) * cos(lat_r) * dx + 
                sin(lon_r) * cos(lat_r) * dy + 
                sin(lat_r) * dz)
    
    
    arg_1 = pow(cos(lon_r) * cos(lat_r), 2)
    arg_2 = pow(sin(lon_r) * cos(lat_r), 2)
    arg_3 = pow(sin(lat_r), 2)
    vertical_norm = sqrt(arg_1 + arg_2 + arg_3)
    r = sqrt(pow(dx, 2) + pow(dy, 2) + pow(dz, 2))

    zangle=arccos(vertical / (r * vertical_norm))
    
    el_angle=((pi / 2.0) - zangle) #/ (pi/180.)  
    az_angle = arctan2(zonal, meridional)
    az_angle[az_angle<0]=az_angle[az_angle<0]+2.*pi
    # if az_angle < 0:
    #     az_angle += 2.0 * pi 
    
    el = el_angle #* (pi/180.)
    Re = 6.371e+03
    zangle_ion=((pi / 2.0) - el - arcsin((r_e / (r_e + h)) * cos(el)))

    lat_ipp = arcsin(sin(lat_r) * cos(zangle_ion) + cos(lat_r) * 
                       sin(zangle_ion) * cos(az_angle))

    lon_ipp = lon_r + arcsin((sin(zangle_ion) * sin(az_angle)) / 
                             (cos(lat_ipp)))
    return  (degrees(lat_ipp),degrees(lon_ipp),degrees(el))