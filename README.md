pyRadioHeadRF95
===============
**pyRadioHeadRF95** is a Python wrapper for the use of *RH_RF95* class of the *RadioHead* library on a Raspberry Pi.

From Feb 2023, it has been replace by lora-daemon to cope with root execution problem :
 - the  daemon code is here : https://gitlab.ensta-bretagne.fr/zerrbe/lora-daemon
 - the Python driver for use on DDBOAT is here : https://gitlab.ensta-bretagne.fr/zerrbe/drivers-ddboat-v2

The library is developed and tested using a Dragino LoRa shield.

The forked version is aimed at working on DDBOATS marine robots, bcm2835 has been included to make the installation easier on the robot :
```bash
cd ~/git
git clone https://gitlab.ensta-bretagne.fr/zerrbe/pyRadioHeadRF95-ddboat.git pyRadioHeadRF95
cd pyRadioHeadRF95/ddboat
# on server LORA (serverId on one byte default 1)
sudo ./rf_reliable_server.bash serverId 
# on client LORA (clientId on one byte different for each client, default 2)
# txMsg is the message to be sent to server
sudo ./rf_reliable_client.bash serverId clientId txMsg
```
Note that repo https://github.com/bnzr/pyRadioHeadRF95.git can also be used (may be outdated) 
```bash
git clone https://github.com/bnzr/pyRadioHeadRF95.git
```

Simple test can be conducted with 2 DDBOATS (clients) and Ground Station (server) :
- Ground Station with ID 224
- DDBOAT 1 with ID 201
- DDBOAT 20 with ID 220

On ground station, run :
```bash
cd ~/git/pyRadioHeadRF95/ddboat
sudo ./rf_reliable_server.bash 224
```
on DDBOAT 1, run :
```bash
cd ~/git/pyRadioHeadRF95/ddboat
sudo ./rf_reliable_client.bash 224 201 "DDBOAT01"
```
and on DDBOAT 20, run :
```bash
cd ~/git/pyRadioHeadRF95/ddboat
sudo ./rf_reliable_client.bash 224 220 "DDBOAT20"
```

Notes on TX power for RF95:
---------
- https://lowpowerlab.com/forum/rf-range-antennas-rfm69-library/how-to-set-and-read-lora-settings-for-better-range/
- https://learn.adafruit.com/radio-featherwing/using-the-rfm-9x-radio

Notes on installing Dragino GPS/LORA shield on RPI 3:
---------
If you want to send the GPS messages by radio tou need the GPS of the Dragino GPS/LORA shield working properly. On DDBOATS, all is already installed and you can skip this section.
If it's not yet installed on your RPI 3, you can use this link to do it :

https://wiki.dragino.com/index.php?title=Getting_GPS_to_work_on_Raspberry_Pi_3_Model_B

Main operations are recalled here :
```bash
sudo vi /boot/config.txt
```
add these lines at the end :

```bash
dtparam=spi=on
dtoverlay=pi3-disable-bt-overlay
core_freq=250
enable_uart=1
force_turbo=1
```

then add **dwc_otg.lpm_enable=0** in /boot/cmdline.txt :
```bash
sudo vi /boot/$ sudo vi /boot/config.txt
cat /boot/config.txt
```
should give something like this :
```bash
dwc_otg.lpm_enable=0 console=serial0,115200 console=tty1 root=PARTUUID=380ee790-02 rootfstype=ext4 elevator=deadline fsck.repair=yes rootwait
```
the you will have to get the archive :
http://www.dragino.com/downloads/index.php?dir=LoraShield/&file=pi3-miniuart-bt-overlay.zip

to decompress and copy the it in **/boot/overlays/** and in */* :
```bash
sudo cp pi3-miniuart-bt-overlay.dtb /boot/overlays/
sudo cp pi3-miniuart-bt-overlay.dtb /
```
then reboot, a device /dev/ttyS0 shlould have been created
```bash
sudo cat /dev/ttyS0
```
should give messages like that
```bash
$GPGSV,3,3,10,19,21,105,24,05,02,183,15*78
$GPGLL,4825.0803,N,00428.3618,W,100520.000,A,A*4F
$GPTXT,01,01,02,ANTSTATUS=OPEN*2B
```

To solve permission problem on /dev/ttyS0 and use it as standard user, try this :
- remove “console=serial0,115200” and “console=tty1” in “/boot/cmdline.txt”
- add the user to the dialout group “sudo adduser your_username dialout”
and reboot.


Notes on TX power for RF95:
---------
- https://lowpowerlab.com/forum/rf-range-antennas-rfm69-library/how-to-set-and-read-lora-settings-for-better-range/
- https://learn.adafruit.com/radio-featherwing/using-the-rfm-9x-radio

Notes on installing Dragino GPS/LORA shield on RPI 3:
---------
If you want to send the GPS messages by radio tou need the GPS of the Dragino GPS/LORA shield working properly. On DDBOATS, all is already installed and you can skip this section.
If it's not yet installed on your RPI 3, you can use this link to do it :

https://wiki.dragino.com/index.php?title=Getting_GPS_to_work_on_Raspberry_Pi_3_Model_B

Main operations are recalled here :
```bash
sudo vi /boot/config.txt
```
add these lines at the end :

```bash
dtparam=spi=on
dtoverlay=pi3-disable-bt-overlay
core_freq=250
enable_uart=1
force_turbo=1
```

then add **dwc_otg.lpm_enable=0** in /boot/cmdline.txt :
```bash
sudo vi /boot/$ sudo vi /boot/config.txt
cat /boot/config.txt
```
should give something like this :
```bash
dwc_otg.lpm_enable=0 console=serial0,115200 console=tty1 root=PARTUUID=380ee790-02 rootfstype=ext4 elevator=deadline fsck.repair=yes rootwait
```
the you will have to get the archive :
http://www.dragino.com/downloads/index.php?dir=LoraShield/&file=pi3-miniuart-bt-overlay.zip

to decompress and copy the it in **/boot/overlays/** and in */* :
```bash
sudo cp pi3-miniuart-bt-overlay.dtb /boot/overlays/
sudo cp pi3-miniuart-bt-overlay.dtb /
```
then reboot, a device /dev/ttyS0 shlould have been created
```bash
sudo cat /dev/ttyS0
```
should give messages like that
```bash
$GPGSV,3,3,10,19,21,105,24,05,02,183,15*78
$GPGLL,4825.0803,N,00428.3618,W,100520.000,A,A*4F
$GPTXT,01,01,02,ANTSTATUS=OPEN*2B
```

To solve permission problem on /dev/ttyS0 and use it as standard user, try this :
- remove “console=serial0,115200” and “console=tty1” in “/boot/cmdline.txt”
- add the user to the dialout group “sudo adduser your_username dialout”
and reboot.


Requirements:
---------
- bcm2835 (http://www.airspayce.com/mikem/bcm2835) 
- cffi (http://cffi.readthedocs.io/en/latest/index.html)

To meet these requirements, the proposed way on DDBOATS is to install **cffi** with apt :
```bash
sudo apt install libffi-dev
sudo pip install cffi
```
and to compile, build and install bcm2835 from the .tar.gz archive:
```bash
tar xf bcm2835-1.55.tar.gz 
cd bcm2835-1.55/
./configure 
make
sudo make install
```

Compiling:
----------
Move to the main directory and run:

	make

Wirings (Dragino LoRa shield):
----------
![Wirings Schema](images/wiring.png "Wirings Schema")

Writing programs using pyRadioHeadRF95
---------------------------------------
- Import the module: ```import pyRadioHeadRF95 as Radio```
* If the program is in a different directory, the path to pyRadioHeadRF95 need to be added to PYTHONPATH

### Using directly the Driver with no Manager
- Instantiate an object of the ```RF95``` class: ```rf95 = Radio.RF95()```
- Call the initalizer: ```rf95.init()```
- Set the frequency: ```rf95.setFrequency(<FREQ>)```
- Set radio transmission power: ```rf95.setTxPower(<dBm>, <useRFO>)```

#### Configuring Bandwidth
Done via the method ```rf95.setSignalBandwidth(<BW>)```

Possible values are listed in ```pyRadioHeadRF95.py```

#### Configuring Spreading Factor 
Done via the method ```rf95.setSpreadingFactor(<SF>)```

Possible values are listed in ```pyRadioHeadRF95.py```

#### Configuring Coding Rate
Done via the method ```rf95.setCodingRate4(<CR_DEN>)```

Possible values are listed in ```pyRadioHeadRF95.py```

#### Sending and Receiving
	
	rf95.send(msg, len(msg))  
	rf95.waitPacketSent()  
	
	
	if rf95.available():  
        (msg, l) = rf95.recv()    


### Using the ReliableDatagram Manager
- Instantiate an object of the ```RF95``` class: ```rf95 = Radio.RF95()``` and initialize it as explained above
- Call the initalizer: ```rf95.managerInit(<MY_ADDRESS>)```, where the address is an integer


#### Sending and Receiving
	
	rf95.sendtoWait(msg, len(msg), destination)  
	
	
	if rf95.available():  
         (msg, l, source) = rf95.recvfromAck()
         
Running Examples:
-----------------
Once the package is compiled run:

	sudo ./examples/rf_server.py

or

	sudo ./examples/rf_reliable_server.py
