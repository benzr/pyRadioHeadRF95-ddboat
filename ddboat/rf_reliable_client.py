#!/usr/bin/python

import sys, os

# Add path to pyRadioHeadRF95 module
sys.path.append(os.path.dirname(__file__) + "/../")

import pyRadioHeadRF95 as radio
import time

SERVER_ADDRESS = 1
CLIENT_ADDRESS = 2 
try:
    SERVER_ADDRESS = int(sys.argv[1])
except:
    pass
try:
    CLIENT_ADDRESS = int(sys.argv[2])
except:
    pass
tx_msg = "Hello"
try:
    tx_msg = sys.argv[3]
except:
    pass

rf95 = radio.RF95()
#rf95.init()
rf95.managerInit(CLIENT_ADDRESS)

rf95.setFrequency(868)
rf95.setTxPower(16, False) # default 14, useRFO=False

print ("StartUp Done!")
cnt = 0

while True:
    cnt += 1
    msg = tx_msg+"_%4.4d"%(cnt)+'\0'
    print ("Sending ",msg," ...")
    ret = rf95.sendtoWait(msg, len(msg), SERVER_ADDRESS)
    print ("Sent " + str(ret))

    time.sleep(0.1)
    
    if rf95.available():
        (msg, l, source) = rf95.recvfromAck()
        print ("Received: " + msg + " (" + str(l) + ") from: " + str(source))

    time.sleep(5)

