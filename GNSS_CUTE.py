from pylab import *
from numpy import *
import georinex as gr
import gzip,subprocess,os
import glob
from GNSS_ON_to_OUT import *
from GNSS_RT_arquivo_baixar import *

#import xarray
#xarray.set_options(use_new_combine_kwarg_defaults=True)
from datetime import datetime, timezone

close('all')

import sys
from PyQt5.QtWidgets import QApplication, QInputDialog, QWidget

def gui_raw_input_text(prompt="Enter value:", title="Input"):
    # Ensure a QApplication instance exists before showing a dialog
    #app = QApplication.instance() or QApplication(sys.argv)
    # Show the modal input dialog
    text, ok = QInputDialog.getText(None, title, prompt)
    if ok:
        return text
    return None  # User clicked Cancel or closed the box

#url0 = gui_raw_input_text("url_input", "User Prompt")
#sta_name=gui_raw_input_text("sta_input", "User Prompt")

def gui_raw_input_item(prompt1="Enter value:", title1="Input",prompt2="Enter value:", title2="Input"):
    url1='https://cddis.nasa.gov/archive/gnss/data/hourly/2026/'
    url2='https://cddis.nasa.gov/archive/gps/data/highrate/2026/'
    url3='https://geoftp.ibge.gov.br/informacoes_sobre_posicionamento_geodesico/rbmc/dados/2026/'
    url4='https://geoftp.ibge.gov.br/informacoes_sobre_posicionamento_geodesico/rbmc/dados_RINEX3/2026/'
    text1, ok= QInputDialog.getItem(None, title1, prompt1, [url1,url2,url3,url4])
    text2, ok= QInputDialog.getItem(None, title2, prompt2, ['brft*','chp*','bele*','salu*'])
    if ok:
        return text1,text2
    return None  # User clicked Cancel or closed the box

url0,sta_name = gui_raw_input_item("url_input", "Url_Prompt","Sta_input", "Sta_Prompt")    
#url0='https://cddis.nasa.gov/archive/gnss/data/hourly/2026/'
#sta_name='brft*'

def gnss_main():
    utc_now = datetime.now(timezone.utc)
    doy = utc_now.strftime("%j")
    uth=utc_now.hour
    print("GNSS_MAIN: Full UTC datetime:", utc_now,uth,doy)
   
    if uth>=10:
        url=url0+doy+'/'+str(uth-1)+'/'
    else:
       url=url0+doy+'/0'+str(uth-1)+'/' 
    
    f=arquvo_baixar(url)
    
    fnn='/home/eak/ACADEMIA/GNSS_NOVO/TEC/ABMF00GLP_R_20240010000_01D_MN.rnx'
    
    fl=sorted(glob.glob('/home/eak/ACADEMIA/RT_GNSS/CUTE_RINEX/'+sta_name+'.gz'))
    #fl=sorted(glob.glob('/home/eak/ACADEMIA/PARECEIRA/PRO_III/GNSS/2020/'+'salu335*'+'.zip'))
    #fl = sorted(glob.glob('/home/eak/ACADEMIA/PARECEIRA/PRO_III/GNSS/2021/SALU*335*.crx'))  #RINEX(MO.crx,MN.crx)=>3
    print (fl)
    for fnc in fl:
        from pathlib import Path
        p=Path(fnc) 
        dir_name=str(p.parent) 
        print (fnc,dir_name) 
        os.chdir(dir_name+'/') 
        fn= decompress_file(fnc) 
        print (fn)
        fno=fn#fnc[:-4]+'.26d'
        #fnn=fnc[:-4]+'.20n'
        info = gr.rinexinfo(fno);hdr = gr.rinexheader(fno)	#RINEX<3 
        #info = gr.rinexinfo(fn);hdr = gr.rinexheader(fn)	#RINEX=>3 
        x,y,z=hdr['APPROX POSITION XYZ'].split() 
        lat_r=degrees(arctan2(float(z),sqrt(float(x)**2.+float(y)**2.)));lon_r=degrees(2*pi+arctan2(float(y),float(x)))-360 
        print (lat_r,lon_r) 
        #if abs(lat_ep-lat_r)<100 and abs(lon_ep-lon_r)<100: 
        bhr=str(uth-1)+':00';ehr=str(uth)+':00'
        lon_r,lat_r,t_n,sat_o,sat_n,lon_ipp,lat_ipp,el_angle,tec,snr1=obs_rinex_to_tec_snr(fno,fnn,bhr,ehr)	#RINEX<3 
            #f=obs_rinex_to_tec_snr(fn,fnn)	#RINEX=>3
            
        #%%PLOTs
        lon0=lon_r;lat0=lat_r
        dlon=lon_ipp-lon0;dlat=lat_ipp-lat0
        dl=sqrt(dlon**2+dlat**2.)
           
        elmx=30;
        lon_ip=lon_ipp[abs(dl)<(90-abs(el_angle))/8]#[logical_and(abs(dl)<elmx/2,abs(el_angle)>elmx)]
        lat_ip=lat_ipp[abs(dl)<(90-abs(el_angle))/8]#[logical_and(abs(dl)<elmx/2,abs(el_angle)>elmx)]
        t_ip=t_n[abs(dl)<(90-abs(el_angle))/8]#[logical_and(abs(dl)<elmx/2,abs(el_angle)>elmx)]
        tec_ip=tec[0:][abs(dl)<(90-abs(el_angle))/8]#[logical_and(abs(dl)<elmx/2,abs(el_angle)>elmx)]
        # tecn=tec_ip[abs(tec_ip)>0];tn=t_ip[abs(tec_ip)>0]
        sn_ip=snr1[abs(dl)<(90-abs(el_angle))/8]
        I_av=convolve(sn_ip,ones((4,))/4,mode='same')
        I2=sn_ip**2
        I2_av=convolve(I2,ones((4,))/4,mode='same')
        s4=(I2_av-I_av**2.)/I_av**2.
        
        t_logic=logical_and(t_ip>=uth-1+0.2,t_ip<=uth-0.2)
        tfin=t_ip[t_logic]
        print (tfin.min(),tfin.max())
        s4=s4[t_logic]
        s4=s4/nanmax(s4)
        dtec=(tec_ip-convolve(tec_ip,ones((8,))/8,mode='same'))[t_logic]
                        
        figure(1,(12,12))
        subplot(121)
        plot(lon_ip-360,lat_ip,'o',markersize=2)
        
        subplot(222)
        plot(tfin,lat_ip[t_logic]+s4)
        #scatter(tfin,lat_ip[t_logic]+s4,c=s4,s=50*s4,cmap=cm.jet,vmax=1,vmin=0)
        hlines(lat_r, tfin.min(), tfin.max(),colors='grey')
        axis((tfin.min(),tfin.max(),-10,5))
        
        
        subplot(224)
        plot(tfin,lat_ip[t_logic]+dtec)
        hlines(lat_r, tfin.min(), tfin.max(),colors='grey')
        #scatter(tfin,lat_ip[t_logic]+dtec,c=dtec,s=200*dtec,cmap=cm.jet,vmax=0.01,vmin=-0.01)
        axis((tfin.min(),tfin.max(),-10,5))
        
        draw()
        pause(0.1)
        show()

#f=gnss_main()
#ioff()
# data2=[]
# for i in range (len(f[:][:])):
# 	ds_ep=f[i][0];tn=f[i][1];tec=f[i][2]
# 	data2.append((ds_ep+0*tn,tn,tec))
# save('data_024.npy',data2)

# Reads the URL from the command line argument
#url = 'https://cddis.nasa.gov/archive/gps/data/highrate/2026/359/26o/02/'#sys.argv[1]