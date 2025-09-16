# -*- coding: utf-8 -*-
"""
Created on Mon Nov 29 19:31:36 2021

@author: Administrator Hao
"""
import re
import serial
import time
import threading

# =============================================================================
# Message_Send = "DDD0"
# Old_Message = Message_Send
# Flag = False
# Status = "0"
# Old_Status = Status
# Start = "0"
# =============================================================================

Flag = False
Message_Send = ""

# All Flags for thread
CHA_flag = False;
CHB_flag = False;
ROT_flag = False;
START_flag = False;
STAT_flag = False;
ATC_flag = False;
AQC_flag = False;
CLP_flag = False;
DOOR_flag = False;
BOX_flag = False;
BLOW_flag = False;
LAMP_flag = False;
FAN_flag = False;
CMM_flag = False;
RST_flag = False;
RUN_flag = False;
DIR_flag = False;
SPD_flag = False;
SPINAIR_flag = False;

# Panel Query Variables
Status = ""
Start = ""
# Sensor Query Variables
Hanger = ""
Door = ""
Tool = ""
TCP = ""
# Spindle Part Query Variables
ERR = ""
WAR = ""
STAB = ""
CONN = ""
RUN = ""
DIR = ""
SPD = ""
AUTO = ""
PWON = ""

arduino = serial.Serial(port='COM4', baudrate=115200, timeout=.05)
time.sleep(4)

# Do not change the codes in following region! For cleaning serial port and testing!!!
##############################################################################
DataNoise = arduino.readline()
arduino.write(bytes("ERR0\n", 'utf-8'))
DataNoise = arduino.readline()#.decode('utf-8').rstrip()  # Program Noise
print(DataNoise)
arduino.write(bytes("ERR0\n", 'utf-8'))
DataNoise = arduino.readline()#.decode('utf-8').rstrip()  # Program Noise
print(DataNoise)
DataNoise = arduino.readline()
print(DataNoise,"Noise Over")
##############################################################################


def write_read(message_send):
    DataArray = ('','','')
    Command = ''
    Argument = ''
    InputCommand = ''
    InputArgument = ''
    
    InputCommand = re.sub("[\u4e00-\u9fa5\0-9\,\。]", "", message_send)
    InputArgument = re.sub("[A-Za-z\u4e00-\u9fa5\,\。]", "", message_send)
    while True: # Write Part: write until the message_send is actually sent
        arduino.write(bytes(message_send + "\n", 'utf-8'))
        time.sleep(0.05)
        while True: # Read Part: Read all the messages in the serial and analyze them
                Data = arduino.readline().decode('utf-8').rstrip()
                #print(Data)
                DataArray = Data.partition(": ")
                #print(DataArray)
                if DataArray[0] == "MIO":
                    Command = re.sub("[\u4e00-\u9fa5\0-9\,\。]", "", DataArray[2])
                    #print("Command: ", Command)
                    Argument = re.sub("[A-Za-z\u4e00-\u9fa5\,\。]", "", DataArray[2])
                    #print("Argument: ",Argument)
                    
                if (InputCommand == Command and InputArgument == Argument) or Data == '':
                    break    
        if (DataArray[2]) == message_send:
            print("Message Send Complete: ", message_send)
            break

def Query_write_read(message_send):
    DataArray = ('','','')
    Command = ''
    Argument = ''
    InputCommand = ''
    InputCommand = re.sub("[\u4e00-\u9fa5\0-9\,\。]", "", message_send)
    while True:
        arduino.write(bytes(message_send + "\n", 'utf-8'))
        time.sleep(0.05)
        while True:
                Data = arduino.readline().decode('utf-8').rstrip()
                DataArray = Data.partition(": ")
                if DataArray[0] == "MIO":
                    Command = re.sub("[\u4e00-\u9fa5\0-9\,\。]", "", DataArray[2])
                    Argument = re.sub("[A-Za-z\u4e00-\u9fa5\,\。]", "", DataArray[2])
                    
                if InputCommand == Command or Data == '':
                    break
        if Command == InputCommand:
            break
        
    #print("Command: ", Command)
    return Argument

# =============================================================================
# def WriteRead():
#     global Flag
#     global Status
#     global Start
#     global Old_Status
#     global Message_Send
#     global Old_Message
#     print("Thread Start!")
#     
#     while Flag == True:
#         #print("here")
#         try:
#             if Message_Send != Old_Message:
#                 #print("here 1")
#                 write_read(Message_Send)
#                 Old_Message = Message_Send
#             else:
#                 if Status == Old_Status or Status == "0":
#                     #print("here 2")
#                     Old_Status = Status
#                     Status = Query_write_read("QSTAT")
#                     print("Old_Status: " ,Old_Status)
#                     print("Status: " ,Status)
#                 else:
#                     #print("here 3")
#                     Start = Query_write_read("QSTART")
#                     print("Start Condition: " ,Start)
#                     if Start == "1":
#                         Flag = False
#         except KeyboardInterrupt:
#             arduino.flushInput
#             arduino.flushOutput
#             arduino.close()
# =============================================================================
            
def WriteRead():
    global Flag
    global Message_Send
    
    global Status
    global Start
    # Panel Query Variables
    global Status
    global Start
    # Sensor Query Variables
    global Hanger
    global Door
    global Tool
    global TCP
    # Spindle Part Query Variables
    global ERR
    global WAR
    global STAB
    global CONN
    global RUN
    global DIR
    global SPD
    global AUTO
    global PWON
    # Flag for sending messages
    global CHA_flag
    global CHB_flag
    global ROT_flag
    global START_flag
    global STAT_flag
    global ATC_flag
    global AQC_flag
    global CLP_flag
    global DOOR_flag
    global BOX_flag
    global BLOW_flag
    global LAMP_flag
    global FAN_flag
    global CMM_flag
    global RST_flag
    global RUN_flag
    global DIR_flag
    global SPD_flag
    global SPINAIR_flag
    
    while True:
        try:
            if CHA_flag == True:
                write_read(Message_Send)
                CHA_flag = False
                
            elif CHB_flag == True:
                write_read(Message_Send)
                CHB_flag = False
                
            elif ROT_flag == True:
                write_read(Message_Send)
                ROT_flag = False
                
            elif START_flag == True:
                write_read(Message_Send)
                START_flag = False
                
            elif STAT_flag == True:
                write_read(Message_Send)
                STAT_flag = False
                
            elif ATC_flag == True:
                write_read(Message_Send)
                ATC_flag = False
                
            elif AQC_flag == True:
                write_read(Message_Send)
                AQC_flag = False
                
            elif CLP_flag == True:
                write_read(Message_Send)
                CLP_flag = False
                
            elif DOOR_flag == True:
                write_read(Message_Send)
                DOOR_flag = False
                
            elif BOX_flag == True:
                write_read(Message_Send)
                BOX_flag = False
                
            elif BLOW_flag == True:
                write_read(Message_Send)
                BLOW_flag = False
                
            elif LAMP_flag == True:
                write_read(Message_Send)
                LAMP_flag = False
                
            elif FAN_flag == True:
                write_read(Message_Send)
                FAN_flag = False
                
            elif CMM_flag == True:
                write_read(Message_Send)
                CMM_flag = False
                
            elif RST_flag == True:
                write_read(Message_Send)
                RST_flag = False
                
            elif RUN_flag == True:
                write_read(Message_Send)
                RUN_flag = False
                
            elif DIR_flag == True:
                write_read(Message_Send)
                DIR_flag = False
                
            elif SPD_flag == True:
                write_read(Message_Send)
                SPD_flag = False
                
            elif SPINAIR_flag == True:
                write_read(Message_Send)
                SPINAIR_flag = False
            else:
                # Panel Query Variables
                Status = Query_write_read("QSTAT")
                Start = Query_write_read("QSTART")
                #print("Status: " ,Status)
                #print("Start Condition: " ,Start)
                # Sensor Query Variables
                Hanger = Query_write_read("QHANGER")
                Door = Query_write_read("QDOOR")
                Tool = Query_write_read("QTOOL")
                TCP = Query_write_read("QTCP")
                # Spindle Part Query Variables
                ERR = Query_write_read("QERR")
                WAR = Query_write_read("QWAR")
                STAB = Query_write_read("QSTAB")
                CONN = Query_write_read("QCONN")
                RUN = Query_write_read("QRUN")
                DIR = Query_write_read("QDIR")
                SPD = Query_write_read("QSPD")
                AUTO = Query_write_read("QAUTO")
                PWON = Query_write_read("QPWON")
            
            time.sleep(0.5)    
            if Flag == True:
                break
        except KeyboardInterrupt:
            arduino.flushInput
            arduino.flushOutput
            arduino.close()

# =============================================================================
# x = "LAMP0"
# test = write_read(x)
# time.sleep(5)
# x = "QSTAT"
# test = Query_write_read(x)
# print("Argument: ",test)
# =============================================================================
count = 0
WR = threading.Thread(target = WriteRead)
WR.start()
# =============================================================================
# Flag = True
# =============================================================================
# =============================================================================
# time.sleep(5)
# CLP_flag = True
# Message_Send = "CLP1"
# time.sleep(5)
# Flag = True
# =============================================================================

while True:
    LAMP_flag = "LAMP0"
    while not LAMP_flag == "":
        pass
    time.sleep(0.1)
    LAMP_flag = "LAMP1"
    while not LAMP_flag == "":
        pass
    count += 1
    if count >= 30:
        Flag = False
        print("Over!!!!!!!")
        break

WR.join()

arduino.flushInput
arduino.flushOutput
arduino.close()