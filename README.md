This repository contains a set of codes to download/read/analyse/plot flash, seismic, and ionospheric scintillation/TEC data in UTCnow-1:UTCnow around the globe.
The codes use GOES2GO, OBSPY and GEORINEX.
The flash data from EARTHDATA/NOAA, seismic data from FDSN client and GNSS data from EARTHDATA.
FLASH_CUTE.py is the flash-code.
SEIS_CUTE.py is the seismic-code.
GNSS_CUTE.py is the scintillation-TEC-code.
GNSS_RT_arquivo_baixar.py downloads the GNSS data.
GNSS_ON_to_OUT.py outputs are S4/TEC, ipp-trajectories from Observation/Navigation arquives.
GNSS_calc_tec_snr.py estimates S4/TEC. 
GNSS_kepler.py and GNSS_ipp.py estimate ipp-trajectories.
GNSS_extra.py is utility code.
CUTE_main.py executes FLASH_CUTE/SEIS_CUTE/GNSS_CUTE at successive UTC.
