#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Dec 27 08:50:36 2026

@author: eak
"""
from numpy import *
import georinex as gr

def tec_calc(f1,f2,lf1,lf2):
    alpha = 40.3e16  # Constante para el cálculo de TECU
    lambda1 = 3e8 / f1
    lambda2 = 3e8 / f2
    const = (f1**2*f2**2)/(alpha*(f1**2 - f2**2))
    tec=const*(lf1 * lambda1 - lf2*lambda2)
    return tec
#%%
def tec_snr_calc (i_so,info,obs,prn,obs_ty):
    # if char.find(prn[i_so],'G')==0:
#         f1 = 1575.42e6;f2 = 1227.60e6;f5=1176.45e+06
#         f_1=f1;f_2=f2
#         lf1=obs.data_vars['L1'].values[:,i_so]
#         lf2=obs.data_vars['L2'].values[:,i_so]
#     if char.find(prn[i_so],'R')==0:#GLONASS
#         f4=1600.99e6;f2=1248.06e6 #L1/L2
#         f_1=f4;f_2=f2
#         lf1=obs.data_vars['L1'].values[:,i_so]
#         lf2=obs.data_vars['L2'].values[:,i_so]
#     if char.find(prn[i_so],'E')==0:#GALILEO
#         f1=1575.42e6;f5=1176.45e6 #L1/L5
#         f_1=f5;f_2=f1
#         lf1=obs.data_vars['L1'].values[:,i_so]
#         lf2=obs.data_vars['L5'].values[:,i_so]
#     if char.find(prn[i_so],'C')==0:#BEIDOU
#         f1=1575.42e6;f5=1176.45e6 #L1/L5
#         f_1=f1;f_2=f5
#         lf1=obs.data_vars['L1'].values[:,i_so]
#         lf2=obs.data_vars['L5'].values[:,i_so]
#     if char.find(prn[i_so],'S')==0:#SBAS
#         f1=1575.42e6;f5=1176.45e6 #L1/L5
#         f_1=f1;f_2=f5
#         lf1=obs.data_vars['L1'].values[:,i_so]
#         lf2=obs.data_vars['L5'].values[:,i_so]
    
    
    if char.find(prn[i_so],'G')==0:
         if int(info['version'])<3:obs_tys=obs_ty
         if int(info['version'])==3:obs_tys=obs_ty['G']
         f1 = 1575.42e6;f2 = 1227.60e6;f5=1176.45e+06
         f_1=f1;f_2=f2
         lf1=obs[obs_tys[abs(char.find(obs_tys,'L1')).argmin()]].values[:,i_so]
         lf2=obs[obs_tys[abs(char.find(obs_tys,'L2')).argmin()]].values[:,i_so]
         snr1=obs[obs_tys[abs(char.find(obs_tys,'S1')).argmin()]].values[:,i_so]
         snr2=obs[obs_tys[abs(char.find(obs_tys,'S2')).argmin()]].values[:,i_so]
    if char.find(prn[i_so],'R')==0:#GLONASS
         if int(info['version'])<3:obs_tys=obs_ty
         if int(info['version'])==3:obs_tys=obs_ty['R']
         f4=1600.99e6;f2=1248.06e6 #L1/L2
         f_1=f4;f_2=f2
         lf1=obs[obs_tys[abs(char.find(obs_tys,'L1')).argmin()]].values[:,i_so]
         lf2=obs[obs_tys[abs(char.find(obs_tys,'L2')).argmin()]].values[:,i_so]
         snr1=obs[obs_tys[abs(char.find(obs_tys,'S1')).argmin()]].values[:,i_so]
         snr2=obs[obs_tys[abs(char.find(obs_tys,'S2')).argmin()]].values[:,i_so]
    if char.find(prn[i_so],'E')==0:#GALILEO
         if int(info['version'])<3:obs_tys=obs_ty
         if int(info['version'])==3:obs_tys=obs_ty['E']
         f1=1575.42e6;f5=1176.45e6 #L1/L5
         f_1=f1;f_2=f5
         lf1=obs[obs_tys[abs(char.find(obs_tys,'L1')).argmin()]].values[:,i_so]
         lf2=obs[obs_tys[abs(char.find(obs_tys,'L5')).argmin()]].values[:,i_so]
         snr1=obs[obs_tys[abs(char.find(obs_tys,'S1')).argmin()]].values[:,i_so]
         snr2=obs[obs_tys[abs(char.find(obs_tys,'S5')).argmin()]].values[:,i_so]
    if char.find(prn[i_so],'C')==0:#BEIDOU
         if int(info['version'])<3:obs_tys=obs_ty
         if int(info['version'])==3:obs_tys=obs_ty['C']
         f1=1575.42e6;f5=1176.45e6 #L1/L5
         f_1=f1;f_2=f5
         lf1=obs[obs_tys[abs(char.find(obs_tys,'L1')).argmin()]].values[:,i_so]
         lf2=obs[obs_tys[abs(char.find(obs_tys,'L5')).argmin()]].values[:,i_so]
         snr1=obs[obs_tys[abs(char.find(obs_tys,'S1')).argmin()]].values[:,i_so]
         snr2=obs[obs_tys[abs(char.find(obs_tys,'S5')).argmin()]].values[:,i_so]
    if char.find(prn[i_so],'S')==0:#SBAS
         if int(info['version'])<3:obs_tys=obs_ty
         if int(info['version'])==3:obs_tys=obs_ty['S']
         f1=1575.42e6;f5=1176.45e6 #L1/L5
         f_1=f1;f_2=f5
         lf1=obs[obs_tys[abs(char.find(obs_tys,'L1')).argmin()]].values[:,i_so]
         lf2=obs[obs_tys[abs(char.find(obs_tys,'L5')).argmin()]].values[:,i_so]
         snr1=obs[obs_tys[abs(char.find(obs_tys,'S1')).argmin()]].values[:,i_so]
         snr2=obs[obs_tys[abs(char.find(obs_tys,'S5')).argmin()]].values[:,i_so]

    
    # lf1[np.isnan(lf1)!=0] = 0
    # lf2[np.isnan(lf2)!=0] = 0
    
    alpha = 40.3e16  # Constante para el cálculo de TECU
    lambda1 = 3e8 / f_1
    lambda2 = 3e8 / f_2
    const = (f_1**2*f_2**2)/(alpha*(f_1**2 - f_2**2))
    tec =const*(lf1 * lambda1 - lf2*lambda2)
    #tec=tec-tec[0]
    return tec,snr1,snr2

#%%
def tec_snr_calc_all(i_so,info,obs,sat_o,obs_ty):
    f1 = 1575.42e6;f2 = 1227.60e6;f5=1176.45e+06
    f1r=1600.99e6;f2r=1248.06e6 
    f2c=1207.14e+06;f6c=1268.52e+06
    if int(info['version'])<3:
        obs_tys=obs_ty
        lf1=obs[obs_tys[where(isin(obs_tys,'L1'))[0][0]]].values[:,i_so]
        lf2=obs[obs_tys[where(isin(obs_tys,'L2'))[0][0]]].values[:,i_so]
        lf5=obs[obs_tys[where(isin(obs_tys,'L5'))[0][0]]].values[:,i_so]
        snr1=obs[obs_tys[where(isin(obs_tys,'S1'))[0][0]]].values[:,i_so]
        snr2=obs[obs_tys[where(isin(obs_tys,'S2'))[0][0]]].values[:,i_so]
        tec=tec_calc(f1,f2 , lf1, lf2)
        #tec=tec-tec[0]
        i_se=where(char.startswith(sat_o,'E'))[0]#GALILEO
        if len(i_se)>0:
            tec_se=tec_calc(f1, f5, lf1, lf5)
            tec[:,i_se]=tec_se[:,i_se]
        i_sr=where(char.startswith(sat_o,'R'))[0]#GLONASS
        if len(i_sr)>0:
            tec_sr=tec_calc(f1r, f2r, lf1, lf2)
            tec[:,i_sr]=tec_sr[:,i_sr]
        i_sc=where(char.startswith(sat_o,'C'))[0]#BEIDEU
        if len(i_sc)>0:
            tec_sc=tec_calc(f1, f5, lf1, lf5)
            tec[:,i_sc]=tec_sc[:,i_sc]
        i_ss=where(char.startswith(sat_o,'S'))[0]#SBAS
        if len(i_ss)>0:
            tec_ss=tec_calc(f1, f5, lf1, lf5)
            tec[:,i_ss]=tec_ss[:,i_ss]
            
    if int(info['version'])==3:
        obs_tys=obs_ty['G']
        lf1=obs[obs_tys[abs(char.find(obs_tys,'L1')).argmin()]].values[:,i_so]
        lf2=obs[obs_tys[abs(char.find(obs_tys,'L2')).argmin()]].values[:,i_so]
        lf5=obs[obs_tys[abs(char.find(obs_tys,'L5')).argmin()]].values[:,i_so]
        snr1=obs[obs_tys[abs(char.find(obs_tys,'S1')).argmin()]].values[:,i_so]
        snr2=obs[obs_tys[abs(char.find(obs_tys,'S2')).argmin()]].values[:,i_so]
        obs_tys=obs_ty['E']
        lf1_se=obs[obs_tys[abs(char.find(obs_tys,'L1X')).argmin()]].values[:,i_so]
        lf5_se=obs[obs_tys[abs(char.find(obs_tys,'L5X')).argmin()]].values[:,i_so]
        snr1_se=obs[obs_tys[abs(char.find(obs_tys,'S1x')).argmin()]].values[:,i_so]
        snr2_se=obs[obs_tys[abs(char.find(obs_tys,'S5x')).argmin()]].values[:,i_so]
        obs_tys=obs_ty['R']
        lf1_sr=obs[obs_tys[abs(char.find(obs_tys,'L1')).argmin()]].values[:,i_so]
        lf2_sr=obs[obs_tys[abs(char.find(obs_tys,'L2')).argmin()]].values[:,i_so]
        snr1_sr=obs[obs_tys[abs(char.find(obs_tys,'S1')).argmin()]].values[:,i_so]
        snr2_sr=obs[obs_tys[abs(char.find(obs_tys,'S2')).argmin()]].values[:,i_so]
        obs_tys=obs_ty['C']
        lf2_sc=obs[obs_tys[abs(char.find(obs_tys,'L2I')).argmin()]].values[:,i_so]
        lf6_sc=obs[obs_tys[abs(char.find(obs_tys,'L6I')).argmin()]].values[:,i_so]
        snr1_sc=obs[obs_tys[abs(char.find(obs_tys,'S2I')).argmin()]].values[:,i_so]
        snr2_sc=obs[obs_tys[abs(char.find(obs_tys,'S6I')).argmin()]].values[:,i_so]
    
        tec=tec_calc(f1,f2 , lf1, lf2)
        #tec=tec-tec[0]
        i_se=where(char.startswith(sat_o,'E'))[0]#GALILEO
        if len(i_se)>0:
            tec_se=tec_calc(f1, f5, lf1_se, lf5_se)
            tec[:,i_se]=tec_se[:,i_se]
            snr1[:,i_se]=snr1_se[:,i_se]
            snr2[:,i_se]=snr2_se[:,i_se]
        i_sr=where(char.startswith(sat_o,'R'))[0]#GLONASS
        if len(i_sr)>0:
            tec_sr=tec_calc(f1r, f2r, lf1_sr, lf2_sr)
            tec[:,i_sr]=tec_sr[:,i_sr]
            snr1[:,i_sr]=snr1_sr[:,i_sr]
            snr2[:,i_sr]=snr2_sr[:,i_sr]
        i_sc=where(char.startswith(sat_o,'C'))[0]#BEIDEU
        if len(i_sc)>0:
            tec_sc=tec_calc(f2c, f6c, lf2_sc, lf6_sc)
            tec[:,i_sc]=tec_sc[:,i_sc]
            snr1[:,i_sc]=snr1_sc[:,i_sc]
            snr2[:,i_sc]=snr2_sc[:,i_sc]
        i_ss=where(char.startswith(sat_o,'S'))[0]#SBAS
        if len(i_ss)>0:
            tec_ss=tec_calc(f1, f5, lf1, lf5)
            tec[:,i_ss]=tec_ss[:,i_ss]
        
    return tec.T,snr1.T,snr2.T