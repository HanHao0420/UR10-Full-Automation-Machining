# -*- coding: utf-8 -*-
"""
Created on Thu Nov 25 18:00:06 2021

@author: Administrator Hao
"""
import urx
import time
import re
import serial
import threading
#import Test20211108
import first_roughing
import first_finishing
import second_top_finishing
import second_right_roughing
import second_right_finishing
import second_left_roughing
import second_left_finishing
import Homing
import ToolingChange
import ToolChange
import LoadHanger
import UnloadHanger
import MotionBetweenOP
# =============================================================================
# import second_left_roughing_test
# import second_right_roughing_t
# =============================================================================

#############################################################  Variables Definition  #############################################################
Flag = False
Change_Tools_flag = False
count = 0

# All Flags for thread
CHA_flag = ""
CHB_flag = ""
ROT_flag = ""
START_flag = ""
STAT_flag = ""
ATC_flag = ""
AQC_flag = ""
CLP_flag = ""
DOOR_flag = ""
BOX_flag = ""
BLOW_flag = ""
LAMP_flag = ""
FAN_flag = ""
CMM_flag = ""
RST_flag = ""
RUN_flag = ""
DIR_flag = ""
SPD_flag = ""
SPINAIR_flag = ""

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

#############################################################  Connections Initialization  #############################################################
rob = urx.Robot("192.168.0.30")
time.sleep(3)
arduino = serial.Serial(port='COM4', baudrate=115200, timeout=.05)
time.sleep(4) # Wait for the Torque Motor to set up

# Do not change the codes in the following region! For cleaning serial port and testing!!!
##############################################################################
DataNoise = arduino.readline()
arduino.write(bytes("ERR0\n", 'utf-8'))
DataNoise = arduino.readline()#.decode('utf-8').rstrip()  # Program Noise
print(DataNoise)
arduino.write(bytes("ERR0\n", 'utf-8'))
DataNoise = arduino.readline()#.decode('utf-8').rstrip()  # Program Noise
print(DataNoise)
DataNoise = arduino.readline()
print(DataNoise)
##############################################################################

#############################################################  Serial Thread Code  #############################################################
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
        #time.sleep(0.01)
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
        #time.sleep(0.01)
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

def WriteRead():
    global Flag
    #global Message_Send
    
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
            commandFlag = False
            if CHA_flag != "":
                write_read(CHA_flag)
                commandFlag = True
                CHA_flag = ""
                
            if CHB_flag != "":
                write_read(CHB_flag)
                commandFlag = True
                CHB_flag = ""
                
            if ROT_flag != "":
                write_read(ROT_flag)
                commandFlag = True
                ROT_flag = ""
                
            if START_flag != "":
                write_read(START_flag)
                commandFlag = True
                START_flag = ""
                
            if STAT_flag != "":
                write_read(STAT_flag)
                commandFlag = True
                STAT_flag = ""
                
            if ATC_flag != "":
                write_read(ATC_flag)
                commandFlag = True
                ATC_flag = ""
                
            if AQC_flag != "":
                write_read(AQC_flag)
                commandFlag = True
                AQC_flag = ""
                
            if CLP_flag != "":
                write_read(CLP_flag)
                commandFlag = True
                CLP_flag = ""
                
            if DOOR_flag != "":
                write_read(DOOR_flag)
                commandFlag = True
                DOOR_flag = ""
                
            if BOX_flag != "":
                write_read(BOX_flag)
                commandFlag = True
                BOX_flag = ""
                
            if BLOW_flag != "":
                write_read(BLOW_flag)
                commandFlag = True
                BLOW_flag = ""
                
            if LAMP_flag != "":
                write_read(LAMP_flag)
                commandFlag = True
                LAMP_flag = ""
                
            if FAN_flag != "":
                write_read(FAN_flag)
                commandFlag = True
                FAN_flag = ""
                
            if CMM_flag != "":
                write_read(CMM_flag)
                commandFlag = True
                CMM_flag = ""
                
            if RST_flag != "":
                write_read(RST_flag)
                commandFlag = True
                RST_flag = ""
                
            if RUN_flag != "":
                write_read(RUN_flag)
                commandFlag = True
                RUN_flag = ""
                
            if DIR_flag != "":
                write_read(DIR_flag)
                commandFlag = True
                DIR_flag = ""
                
            if SPD_flag != "":
                write_read(SPD_flag)
                commandFlag = True
                SPD_flag = ""
                
            if SPINAIR_flag != "":
                write_read(SPINAIR_flag)
                commandFlag = True
                SPINAIR_flag = ""
                
            if commandFlag == False:
                # Panel Query Variables
                Status = Query_write_read("QSTAT")
                Start = Query_write_read("QSTART")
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
                
            time.sleep(0.005)
            if Flag == True:
                break
        except KeyboardInterrupt:
            arduino.flushInput
            arduino.flushOutput
            arduino.close()

#############################################################  Tool Change Code  #############################################################
def Change_Tools(process):
    global TCP
    global CMM_flag
    global Tool
    global ATC_flag
    global RUN_flag
    global CLP_flag
    
    if process == 1: # Change to Gripper
        try:
            if TCP == "0010" and Tool == "1100":
                # Close CMM
                CMM_flag = "CMM0"
                while not CMM_flag == "":
                    #print("Close CMM")
                    pass
                
                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                rob.send_program(ToolChange.GO_to_CMMPos())
                time.sleep(3)
                while rob.is_program_running():
                    #print("Go to CMM Position")
                    time.sleep(0.1)
                time.sleep(1)
                    
                if rob.get_digital_out(6) == True:                
                    if Tool == "1110":
                        #Release CMM
                        ATC_flag = "ATC1"
                        while not ATC_flag == "":
                            #print("Release CMM")
                            pass
                        time.sleep(0.5)
                        
                        # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                        rob.send_program(ToolChange.CMMPos_to_GripperPos())
                        time.sleep(3)
                        while rob.is_program_running():
                            #print("Moving from CMM Position to Gripper Position")
                            time.sleep(0.1)
                    
                        if rob.get_digital_out(6) == True:                          
                            #Grab Gripper
                            ATC_flag = "ATC0"
                            while not ATC_flag == "":
                                #print("Grab Gripper")
                                pass
                            time.sleep(1)
                            
                            if TCP == "1000":
                                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                                rob.send_program(ToolChange.Leaving_GripperPos())
                                time.sleep(3)
                                while rob.is_program_running():
                                    #print("Leaving Gripper Position")
                                    time.sleep(0.1)
                                time.sleep(1)
                    
            elif TCP == "0100" and  Tool == "1010":
                # Stop Spindle
                RUN_flag = "RUN0"
                while not RUN_flag == "":
                    #print("Stop Spindle")
                    pass
                time.sleep(1)
                
                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                rob.send_program(ToolChange.GO_to_SpindlePos())
                time.sleep(3)
                while rob.is_program_running():
                    #print("Go to Spindle Position")
                    time.sleep(0.1)
                time.sleep(1)
                                    
                if rob.get_digital_out(6) == True:  
                    if Tool == "1110":
                        #Release Spindle
                        ATC_flag = "ATC1"
                        while not ATC_flag == "":
                            #print("Release Spindle")
                            pass
                        time.sleep(1)
                        
                        # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                        rob.send_program(ToolChange.SpindlePos_to_GripperPos())
                        time.sleep(3)
                        while rob.is_program_running():
                            #print("Moving from Spindle Position to Gripper Position")
                            time.sleep(0.1)
                                            
                        if rob.get_digital_out(6) == True:  
                            #Grab Gripper
                            ATC_flag = "ATC0"
                            while not ATC_flag == "":
                                #print("Grab Gripper")
                                pass
                            time.sleep(1)
                            
                            if TCP == "1000":
                                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                                rob.send_program(ToolChange.Leaving_GripperPos())
                                time.sleep(3)
                                while rob.is_program_running():
                                    #print("Leaving Gripper Position")
                                    time.sleep(0.1)
                                time.sleep(1)
                    
            elif TCP == "0000" and  Tool == "1110":
                #Release
                ATC_flag = "ATC1"
                while not ATC_flag == "":
                    pass
                time.sleep(1)
                
                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                rob.send_program(ToolChange.No_tool_GO_to_GripperPos())
                time.sleep(3)
                while rob.is_program_running():
                    #print("Go to Gripper Position")
                    time.sleep(0.1)
                                    
                if rob.get_digital_out(6) == True:  
                    #Grab Gripper
                    ATC_flag = "ATC0"
                    while not ATC_flag == "":
                        #print("Grab Gripper")
                        pass
                    time.sleep(1)
                    
                    if TCP == "1000":
                        # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                        rob.send_program(ToolChange.Leaving_GripperPos())
                        time.sleep(3)
                        while rob.is_program_running():
                            #print("Leaving Gripper Position")
                            time.sleep(0.1)
                        time.sleep(1)
                        
            elif TCP == "1000":
                rob.set_digital_out(6,True)
        
        except KeyboardInterrupt:
            arduino.flushInput
            arduino.flushOutput
            arduino.close()
        
    elif process == 2: # Change to Spindle
        try:
            if  TCP == "0010" and Tool == "1100":
                # Close CMM
                CMM_flag = "CMM0"
                while not CMM_flag == "":
                    #print("Close CMM")
                    pass
                
                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                rob.send_program(ToolChange.GO_to_CMMPos())
                time.sleep(3)
                while rob.is_program_running():
                    #print("Go to CMM Position")
                    time.sleep(0.1)
                
                if rob.get_digital_out(6) == True:  
                    if Tool == "1110":
                        #Release CMM
                        ATC_flag = "ATC1"
                        while not ATC_flag == "":
                            #print("Release CMM")
                            pass
                        time.sleep(1)
                        
                        # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                        rob.send_program(ToolChange.CMMPos_to_SpindlePos())
                        time.sleep(3)
                        while rob.is_program_running():
                            #print("Moving from CMM Position to Spindle Position")
                            time.sleep(0.1)
                        time.sleep(1)
                                            
                        if rob.get_digital_out(6) == True:  
                            #Grab Spindle
                            ATC_flag = "ATC0"
                            while not ATC_flag == "":
                                #print("Grab Spindle")
                                pass
                            time.sleep(1)
                            
                            if TCP == "0100":
                                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                                rob.send_program(ToolChange.Leaving_SpindlePos())
                                time.sleep(3)
                                while rob.is_program_running():
                                    #print("Leaving Spindle Position")
                                    time.sleep(0.1)
                                time.sleep(1)
                
            elif  TCP == "1000" and Tool == "0110":
                # Release Gripper
                CLP_flag = "CLP0"
                while not CLP_flag == "":
                    #print("Release Gripper")
                    pass
                
                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                rob.send_program(ToolChange.GO_to_GripperPos())
                time.sleep(3)
                while rob.is_program_running():
                    #print("Go to Gripper Position")
                    time.sleep(0.1)
                time.sleep(1)
                                    
                if rob.get_digital_out(6) == True:  
                    if Tool == "1110":
                        #Release Gripper
                        ATC_flag = "ATC1"
                        while not ATC_flag == "":
                            #print("Release Gripper")
                            pass
                        time.sleep(1)
                        
                        # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                        rob.send_program(ToolChange.GripperPos_to_SpindlePos())
                        time.sleep(3)
                        while rob.is_program_running():
                            #print("Moving from Gripper Position to Spindle Position")
                            time.sleep(0.1)
                        time.sleep(1)
                                            
                        if rob.get_digital_out(6) == True:  
                            #Grab Spindle
                            ATC_flag = "ATC0"
                            while not ATC_flag == "":
                                #print("Grab Spindle")
                                pass
                            time.sleep(1)
                            
                            if TCP == "0100":
                                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                                rob.send_program(ToolChange.Leaving_SpindlePos())
                                time.sleep(3)
                                while rob.is_program_running():
                                    #print("Leaving Spindle Position")
                                    time.sleep(0.1)
                                time.sleep(1)
                        
            elif TCP == "0000" and  Tool == "1110":
                #Grab Gripper
                ATC_flag = "ATC0"
                while not ATC_flag == "":
                    #print("Grab Gripper")
                    pass
                time.sleep(1)
                
                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                rob.send_program(ToolChange.No_tool_GO_to_SpindlePos())
                time.sleep(3)
                while rob.is_program_running():
                    #print("Go to Spindle Position")
                    time.sleep(0.1)
                time.sleep(1)
                                    
                if rob.get_digital_out(6) == True:  
                    #Grab Spindle
                    ATC_flag = "ATC0"
                    while not ATC_flag == "":
                        #print("Grab Spindle")
                        pass
                    time.sleep(1)
                    
                    if TCP == "0100":
                        # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                        rob.send_program(ToolChange.Leaving_SpindlePos())
                        time.sleep(3)
                        while rob.is_program_running():
                            #print("Leaving Spindle Position")
                            time.sleep(0.1)
                        time.sleep(1)
                        
            elif TCP == "0100":
                rob.set_digital_out(6,True)
        
        except KeyboardInterrupt:
            arduino.flushInput
            arduino.flushOutput
            arduino.close()
        
    elif process == 3: # Change to CMM
        try:
            if  TCP == "1000" and Tool == "0110":
                # Release Gripper
                CLP_flag = "CLP0"
                while not CLP_flag == "":
                    #print("Release Gripper")
                    pass
                time.sleep(1)
                
                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                rob.send_program(ToolChange.GO_to_GripperPos())
                time.sleep(3)
                while rob.is_program_running():
                    #print("Go to Spindle Position")
                    time.sleep(0.1)
                time.sleep(1)
                                    
                if rob.get_digital_out(6) == True:  
                    if Tool == "1110":
                        #Release Gripper
                        ATC_flag = "ATC1"
                        while not ATC_flag == "":
                            #print("Release Gripper")
                            pass
                        time.sleep(1)
                        
                        # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                        rob.send_program(ToolChange.GripperPos_to_CMMPos())
                        time.sleep(3)
                        while rob.is_program_running():
                            #print("Moving from Gripper Position to CMM Position")
                            time.sleep(0.1)
                        time.sleep(1)
                                            
                        if rob.get_digital_out(6) == True:  
                            #Grab CMM
                            ATC_flag = "ATC0"
                            while not ATC_flag == "":
                                #print("Grab CMM")
                                pass
                            time.sleep(1)
                            
                            if TCP == "0010":
                                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                                rob.send_program(ToolChange.Leaving_CMMPos())
                                time.sleep(3)
                                while rob.is_program_running():
                                    #print("Leaving CMM Position")
                                    time.sleep(0.1)
                                time.sleep(1)
                
            elif  TCP == "0100" and Tool == "1010":
                # Stop Spindle
                RUN_flag = "RUN0"
                while not RUN_flag == "":
                    #print("Stop Spindle")
                    pass
                time.sleep(1)
                
                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                rob.send_program(ToolChange.GO_to_SpindlePos())
                time.sleep(3)
                while rob.is_program_running():
                    #print("Go to Spindle Position")
                    time.sleep(0.1)
                time.sleep(1)
                    
                                    
                if rob.get_digital_out(6) == True:  
                    if Tool == "1110":
                        #Release Spindle
                        ATC_flag = "ATC1"
                        while not ATC_flag == "":
                            #print("Release Spindle")
                            pass
                        time.sleep(1)
                        
                        # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                        rob.send_program(ToolChange.SpindlePos_to_CMMPos())
                        time.sleep(3)
                        while rob.is_program_running():
                            #print("Moving from Spindle Position to CMM Position")
                            time.sleep(0.1)
                        time.sleep(1)
                                            
                        if rob.get_digital_out(6) == True:  
                            #Grab CMM
                            ATC_flag = "ATC0"
                            while not ATC_flag == "":
                                #print("Grab CMM")
                                pass
                            time.sleep(1)
                            
                            if TCP == "0010":
                                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                                rob.send_program(ToolChange.Leaving_CMMPos())
                                time.sleep(3)
                                while rob.is_program_running():
                                    #print("Leaving CMM Position")
                                    time.sleep(0.1)
                                time.sleep(1)
                        
            elif TCP == "0000" and  Tool == "1110":
                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                rob.send_program(ToolChange.No_tool_GO_to_CMMPos())
                time.sleep(3)
                while rob.is_program_running():
                    #print("Go to Spindle Position")
                    time.sleep(0.1)
                time.sleep(1)
                                    
                if rob.get_digital_out(6) == True:  
                    #Grab CMM
                    ATC_flag = "ATC0"
                    while not ATC_flag == "":
                        #print("Grab CMM")
                        pass
                    time.sleep(1)
                    
                    if TCP == "0010":
                        # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                        rob.send_program(ToolChange.Leaving_CMMPos())
                        time.sleep(3)
                        while rob.is_program_running():
                            #print("Leaving Spindle Position")
                            time.sleep(0.1)
                        time.sleep(1)
            
            elif TCP == "0010":
                rob.set_digital_out(6,True)
                
        except KeyboardInterrupt:
            arduino.flushInput
            arduino.flushOutput
            arduino.close()

#############################################################  Load and Unload Hangers Code  #############################################################
def Load_Hanger():
    global Hanger
    global CLP_flag
    global CHA_flag
    isHangerLoad = False
    
    if Hanger[0] == "1":
        try:
            # Release Gripper
            CLP_flag = "CLP0"
            while not CLP_flag == "":
                #print("Release Gripper")
                pass
            
            #Release Fixture A
            CHA_flag = "CHA0"
            while not CHA_flag == "":
                pass
            
            # Send Robot Program(If another program is send while a program is running the first program is aborded.)
            rob.send_program(LoadHanger.Hanger1_to_op1_Pick())
            time.sleep(3)
            while rob.is_program_running():
                #print("Picking Hanger at Hanger1 Position")
                time.sleep(0.1)
                                
            if rob.get_digital_out(6) == True:  
                # Lock Gripper
                CLP_flag = "CLP1"
                while not CLP_flag == "":
                    #print("Lock Gripper")
                    pass
                
                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                rob.send_program(LoadHanger.Hanger1_to_op1_Place())
                time.sleep(3)
                while rob.is_program_running():
                    #print("Hanger1 Position to op1 Position")
                    time.sleep(0.1)
                                    
                if rob.get_digital_out(6) == True:  
                    # Release Gripper
                    CLP_flag = "CLP0"
                    while not CLP_flag == "":
                        #print("Release Gripper")
                        pass
                    
                    # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                    rob.send_program(LoadHanger.Hanger1_to_op1_Leave())
                    time.sleep(3)
                    while rob.is_program_running():
                        #print("Leaving op1 Position")
                        time.sleep(0.1)
                                        
                    if rob.get_digital_out(6) == True:  
                        # Fixture A Auto Motion
                        CHA_flag = "CHA9"
                        while not CHA_flag == "":
                            pass
                        time.sleep(1.5)
                        
                        if Hanger[0] == "0":
                            isHangerLoad = True
            
        except KeyboardInterrupt:
            arduino.flushInput()
            arduino.flushOutput
            arduino.close()
            
    elif Hanger[1] == "1":
        try:
            # Release Gripper
            CLP_flag = "CLP0"
            while not CLP_flag == "":
                #print("Release Gripper")
                pass
            
            #Release Fixture A
            CHA_flag = "CHA0"
            while not CHA_flag == "":
                pass
            
            # Send Robot Program(If another program is send while a program is running the first program is aborded.)
            rob.send_program(LoadHanger.Hanger2_to_op1_Pick())
            time.sleep(3)
            while rob.is_program_running():
                #print("Picking Hanger at Hanger2 Position")
                time.sleep(0.1)
                                
            if rob.get_digital_out(6) == True:  
                # Lock Gripper
                CLP_flag = "CLP1"
                while not CLP_flag == "":
                    #print("Lock Gripper")
                    pass
                
                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                rob.send_program(LoadHanger.Hanger2_to_op1_Place())
                time.sleep(3)
                while rob.is_program_running():
                    #print("Hanger2 Position to op1 Position")
                    time.sleep(0.1)
                                    
                if rob.get_digital_out(6) == True:  
                    # Release Gripper
                    CLP_flag = "CLP0"
                    while not CLP_flag == "":
                        #print("Release Gripper")
                        pass
                    
                    # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                    rob.send_program(LoadHanger.Hanger2_to_op1_Leave())
                    time.sleep(3)
                    while rob.is_program_running():
                        #print("Leaving op1 Position")
                        time.sleep(0.1)
                                        
                    if rob.get_digital_out(6) == True:  
                        # Fixture A Auto Motion
                        CHA_flag = "CHA9"
                        while not CHA_flag == "":
                            pass
                        time.sleep(1.5)
                        
                        if Hanger[1] == "0":
                            isHangerLoad = True
        
        except KeyboardInterrupt:
            arduino.flushInput()
            arduino.flushOutput
            arduino.close()
                
    else:
        print("There's no Hanger for Load")
            
    return isHangerLoad

def Unload_Hanger():
    global Hanger
    global CLP_flag
    global CHB_flag
    global ROT_flag
    isHangerUnload = False
    
    if Hanger[2] == "0":
        try:
            # Release Gripper
            CLP_flag = "CLP0"
            while not CLP_flag == "":
                #print("Release Gripper")
                pass
            
            #Set Rotary Table to Middle Position
            ROT_flag = "ROT4"
            while not ROT_flag == "":
                pass
            
            # Send Robot Program(If another program is send while a program is running the first program is aborded.)
            rob.send_program(UnloadHanger.op2_to_Hanger3_Pick())
            time.sleep(3)
            while rob.is_program_running():
                #print("Picking Hanger at op2 Position")
                time.sleep(0.1)
                                
            if rob.get_digital_out(6) == True:  
                # Lock Gripper
                CLP_flag = "CLP1"
                while not CLP_flag == "":
                    #print("Lock Gripper")
                    pass
                
                #Release Fixture B
                CHB_flag = "CHB0"
                while not CHB_flag == "":
                    pass
                
                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                rob.send_program(UnloadHanger.op2_to_Hanger3_Place())
                time.sleep(3)
                while rob.is_program_running():
                    #print("op2 Position to Hanger3 Position")
                    time.sleep(0.1)
                                    
                if rob.get_digital_out(6) == True:  
                    # Release Gripper
                    CLP_flag = "CLP0"
                    while not CLP_flag == "":
                        #print("Release Gripper")
                        pass
                    
                    time.sleep(2)
                    if Hanger[2] == "1":
                        # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                        rob.send_program(UnloadHanger.op2_to_Hanger3_Leave())
                        time.sleep(3)
                        while rob.is_program_running():
                            #print("Leaving Hanger3 Position")
                            time.sleep(0.1)
                        isHangerUnload = True
            
        except KeyboardInterrupt:
            arduino.flushInput()
            arduino.flushOutput
            arduino.close()
            
    elif Hanger[3] == "0":
        try:
            # Release Gripper
            CLP_flag = "CLP0"
            while not CLP_flag == "":
                #print("Release Gripper")
                pass
            time.sleep(1)
            
            #Set Rotary Table to Middle Position
            ROT_flag = "ROT4"
            while not ROT_flag == "":
                pass
            
            # Send Robot Program(If another program is send while a program is running the first program is aborded.)
            rob.send_program(UnloadHanger.op2_to_Hanger4_Pick())
            time.sleep(3)
            while rob.is_program_running():
                #print("Picking Hanger at op2 Position")
                time.sleep(0.1)
            time.sleep(1)
                                
            if rob.get_digital_out(6) == True:  
                # Lock Gripper
                CLP_flag = "CLP1"
                while not CLP_flag == "":
                    #print("Lock Gripper")
                    pass
                
                #Release Fixture B
                CHB_flag = "CHB0"
                while not CHB_flag == "":
                    pass
                
                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                rob.send_program(UnloadHanger.op2_to_Hanger4_Place())
                time.sleep(3)
                while rob.is_program_running():
                    #print("op2 Position to Hanger4 Position")
                    time.sleep(0.1)
                                    
                if rob.get_digital_out(6) == True:  
                    # Release Gripper
                    CLP_flag = "CLP0"
                    while not CLP_flag == "":
                        #print("Release Gripper")
                        pass
                    
                    time.sleep(2)
                    if Hanger[3] == "1":
                        # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                        rob.send_program(UnloadHanger.op2_to_Hanger4_Leave())
                        time.sleep(3)
                        while rob.is_program_running():
                            #print("Leaving Hanger4 Position")
                            time.sleep(0.1)
                        
                        isHangerUnload = True
                
        except KeyboardInterrupt:
            arduino.flushInput()
            arduino.flushOutput
            arduino.close()
            
    else:
        print("There's no place for Hanger Unload")
    
    return isHangerUnload

#############################################################  Motions between op1 and op2 Code  #############################################################
def Motion_Between_OP(Motion):
    global CLP_flag
    global CHA_flag
    global CHB_flag
    global ROT_flag
    
    if Motion == 1: # OP1 to OP2
        try:
            # Release Gripper
            CLP_flag = "CLP0"
            while not CLP_flag == "":
                pass
            
            #Set Rotary Table to Middle Position
            ROT_flag = "ROT4"
            while not ROT_flag == "":
                pass
            
            #Release Fixture B
            CHB_flag = "CHB0"
            while not CHB_flag == "":
                pass
            
            # Send Robot Program(If another program is send while a program is running the first program is aborded.)
            rob.send_program(MotionBetweenOP.op1_to_op2_Pick())
            time.sleep(3)
            while rob.is_program_running():
                pass
                                
            if rob.get_digital_out(6) == True:  
                # Lock Gripper
                CLP_flag = "CLP1"
                while not CLP_flag == "":
                    pass
                
                #Release Fixture A
                CHA_flag = "CHA0"
                while not CHA_flag == "":
                    pass
                
                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                rob.send_program(MotionBetweenOP.op1_to_op2_Place())
                time.sleep(3)
                while rob.is_program_running():
                    time.sleep(0.1)
                                    
                if rob.get_digital_out(6) == True:  
                    # Release Gripper
                    CLP_flag = "CLP0"
                    while not CLP_flag == "":
                        pass
                    
                    # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                    rob.send_program(MotionBetweenOP.op1_to_op2_Leave())
                    time.sleep(3)
                    while rob.is_program_running():
                        time.sleep(0.1)
                                        
                    if rob.get_digital_out(6) == True:  
                        # Fixture B Auto Motion
                        CHB_flag = "CHB9"
                        while not CHB_flag == "":
                            pass
                        time.sleep(1)
            
        except KeyboardInterrupt:
            arduino.flushInput()
            arduino.flushOutput
            arduino.close()
            
    elif Motion == 2: # OP2 to OP1
        try:
            # Release Gripper
            CLP_flag = "CLP0"
            while not CLP_flag == "":
                pass
            
            #Set Rotary Table to Middle Position
            ROT_flag = "ROT4"
            while not ROT_flag == "":
                pass
            
            #Release Fixture A
            CHA_flag = "CHA0"
            while not CHA_flag == "":
                pass
            
            # Send Robot Program(If another program is send while a program is running the first program is aborded.)
            rob.send_program(MotionBetweenOP.op2_to_op1_Pick())
            time.sleep(3)
            while rob.is_program_running():
                time.sleep(0.1)
                                
            if rob.get_digital_out(6) == True:  
                # Lock Gripper
                CLP_flag = "CLP1"
                while not CLP_flag == "":
                    pass
                
                #Release Fixture B
                CHB_flag = "CHB0"
                while not CHB_flag == "":
                    pass
                
                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                rob.send_program(MotionBetweenOP.op2_to_op1_Place())
                time.sleep(3)
                while rob.is_program_running():
                    time.sleep(0.1)
                                    
                if rob.get_digital_out(6) == True:  
                    # Release Gripper
                    CLP_flag = "CLP0"
                    while not CLP_flag == "":
                        pass
                    
                    # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                    rob.send_program(MotionBetweenOP.op2_to_op1_Leave())
                    time.sleep(3)
                    while rob.is_program_running():
                        time.sleep(0.1)
                                        
                    if rob.get_digital_out(6) == True:  
                        # Fixture A Auto Motion
                        CHA_flag = "CHA9"
                        while not CHA_flag == "":
                            pass
                        time.sleep(1)
            
            
        except KeyboardInterrupt:
            arduino.flushInput()
            arduino.flushOutput
            arduino.close()

#############################################################  Tooling Change Code  #############################################################
def Tooling_Change(Process):
    global RUN_flag
    global BOX_flag
    global AQC_flag
    
    if Process == 1: # Change from Cutter to Grinder
        try:
            # Stop Spindle
            RUN_flag = "RUN0"
            while not RUN_flag == "":
                #print("Stop Spindle")
                pass
            
            # Open Box
            BOX_flag = "BOX1"
            while not BOX_flag == "":
                #print("Open Box")
                pass
            
            # Send Robot Program(If another program is send while a program is running the first program is aborded.)
            rob.send_program(ToolingChange.Go_to_CutterPos())
            time.sleep(3)
            while rob.is_program_running():
                #print("Going to Cutter Position")
                time.sleep(0.1)
                                
            if rob.get_digital_out(6) == True:  
                # Release Cutter
                AQC_flag = "AQC1"
                while not AQC_flag == "":
                    #print("Release Cutter")
                    pass
                time.sleep(0.5)
                
                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                rob.send_program(ToolingChange.CutterPos_to_GrinderPos())
                time.sleep(3)
                while rob.is_program_running():
                    #print("Tool Changing")
                    time.sleep(0.1)
                                    
                if rob.get_digital_out(6) == True:  
                    # Grab Grinder
                    AQC_flag = "AQC0"
                    while not AQC_flag == "":
                        #print("Grab Grinder")
                        pass
                    
                    # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                    rob.send_program(ToolingChange.Leave_GrinderPos())
                    time.sleep(3)
                    while rob.is_program_running():
                        #print("Leaving Grinder Position")
                        time.sleep(0.1)
                                        
                    if rob.get_digital_out(6) == True:  
                        # Close Tool Box
                        BOX_flag = "BOX0"
                        while not BOX_flag == "":
                            #print("Close Box")
                            pass
            
        except KeyboardInterrupt:
            arduino.flushInput()
            arduino.flushOutput
            arduino.close()
            
    elif Process == 2:
        try:
            # Stop Spindle
            RUN_flag = "RUN0"
            while not RUN_flag == "":
                #print("Stop Spindle")
                pass
            
            # Open Box
            BOX_flag = "BOX1"
            while not BOX_flag == "":
                #print("Open Box")
                pass
                
            # Send Robot Program(If another program is send while a program is running the first program is aborded.)
            rob.send_program(ToolingChange.Go_to_GrinderPos())
            time.sleep(3)
            while rob.is_program_running():
                #print("Going to Grinder Position")
                time.sleep(0.1)
                                 
            if rob.get_digital_out(6) == True:     
                # Release Grinder
                AQC_flag = "AQC1"
                while not AQC_flag == "":
                    #print("Release Grinder")
                    pass
                    
                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                rob.send_program(ToolingChange.GrinderPos_to_CutterPos())
                time.sleep(3)
                while rob.is_program_running():
                    #print("Tool Changing")
                    time.sleep(0.1)
                                    
                if rob.get_digital_out(6) == True:  
                    # Grab Cutter
                    AQC_flag = "AQC0"
                    while not AQC_flag == "":
                        #print("Grab Cutter")
                        pass
                    
                    # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                    rob.send_program(ToolingChange.Leave_CutterPos())
                    time.sleep(3)
                    while rob.is_program_running():
                        #print("Leaving Cutter Position")
                        time.sleep(0.1)
                                        
                    if rob.get_digital_out(6) == True:  
                        # Close Tool Box
                        BOX_flag = "BOX0"
                        while not BOX_flag == "":
                            #print("Close Box")
                            pass
                
        except KeyboardInterrupt:
            arduino.flushInput()
            arduino.flushOutput
            arduino.close()

#############################################################  Main Code  #############################################################
try:
    WriteReadThread = threading.Thread(target = WriteRead)
    WriteReadThread.start()
    time.sleep(3)
    
    LAMP_flag = "LAMP1"
    while not LAMP_flag == "":
        pass
    
    #Set Rotary Table to Middle Position
    ROT_flag = "ROT9"
    while not ROT_flag == "":
        pass
    time.sleep(20)
    
    count = 0
    while True:
        if Status == "1" and rob.is_program_running() != True: # FixA Deburring
# =============================================================================
#             while True:
#                 LAMP_flag = "LAMP0"
#                 while not LAMP_flag == "":
#                     pass
#                 LAMP_flag = "LAMP1"
#                 while not LAMP_flag == "":
#                     pass
#                 count += 1
#                 if count >= 30:
#                     break
# =============================================================================
# =============================================================================
#             #Motion_Between_OP(1)
#             #Change_Tools(1)
#             #Tooling_Change(1)
#             Unload_Hanger()
#             
#             time.sleep(5)
#             
#             #Motion_Between_OP(2)
#             #Change_Tools(1)
#             #Tooling_Change(2)
#             # Set Status and Start to zero after movement finish
#             
#             STAT_flag = "STAT0"
#             while not RUN_flag == "":
#                 #print("Setting State to zero")
#                 pass
#             START_flag = "START0"
#             while not START_flag == "":
#                 #print("Setting Start condition to zero")
#                 pass
#             time.sleep(1)
#             Flag = True
#             WriteReadThread.join()
# =============================================================================
# =============================================================================
#             # Stop Spindle
#             RUN_flag = "RUN0"
#             while not RUN_flag == "":
#                 #print("Stop Spindle")
#                 pass
#             time.sleep(1)
#             
#             # Set Spindle Speed
#             SPD_flag = "SPD4"
#             while not SPD_flag == "":
#                 #print("Set Spindle Speed to 15000 rpm")
#                 pass
#             
#             # Run Spindle
#             RUN_flag = "RUN1"
#             while not RUN_flag == "":
#                 #print("Run Spindle")
#                 pass
#             
#             # Wait until Spindle achieved 90% speed
#             while not STAB == "1":
#                 pass
#             
#             rob.send_program(Test20211108.Test())
#             time.sleep(5)
#             while rob.is_program_running():
#                  #print("Test Ongoing")
#                  time.sleep(0.1)
#             
#             # Stop Spindle
#             RUN_flag = "RUN0"
#             while not RUN_flag == "":
#                 #print("Stop Spindle")
#                 pass
#             time.sleep(1)
#             
#             # Set Status and Start to zero after movement finish
#             STAT_flag = "STAT0"
#             while not RUN_flag == "":
#                 #print("Setting State to zero")
#                 pass
#             START_flag = "START0"
#             while not START_flag == "":
#                 #print("Setting Start condition to zero")
#                 pass
#             time.sleep(1)
# =============================================================================
            
            ###################################################################
            try: 
                # Change Tool to Spindle
                Change_Tools(2)
                time.sleep(1)
                
                # Set Spindle Speed
                SPD_flag = "SPD4"
                while not SPD_flag == "":
                    #print("Set Spindle Speed to 15000 rpm")
                    pass
                
                # Run Spindle
                RUN_flag = "RUN1"
                while not RUN_flag == "":
                    #print("Run Spindle")
                    pass
                
                # Wait until Spindle achieved 90% speed
                while not STAB == "1":
                    pass
                
                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                rob.send_program(first_roughing.first_roughing())
                time.sleep(5)
                while rob.is_program_running():
                    #print("Fixture A Roughing Process Ongoing")
                    time.sleep(0.1)
                                    
                if rob.get_digital_out(6) == True:  
                    # Change Tooling to Grinder
                    Tooling_Change(1)
                    time.sleep(0.5)
                                        
                    if rob.get_digital_out(6) == True:  
                        # Set Spindle Speed
                        SPD_flag = "SPD2"
                        while not SPD_flag == "":
                            #print("Set Spindle Speed to 5000 rpm")
                            pass
                        
                        # Run Spindle
                        RUN_flag = "RUN1"
                        while not RUN_flag == "":
                            #print("Run Spindle")
                            pass
                        
                        # Wait until Spindle achieved 90% speed
                        while not STAB == "1":
                            pass
                        
                        # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                        rob.send_program(first_finishing.first_finishing())
                        time.sleep(5)
                        while rob.is_program_running():
                            #print("Fixture A Grinding Process Ongoing")
                            time.sleep(0.1)
                                            
                        if rob.get_digital_out(6) == True:  
                            # Change Tooling to Cutter
                            Tooling_Change(2)
                            time.sleep(0.5)
                
            except KeyboardInterrupt:
                arduino.flushInput()
                arduino.flushOutput
                arduino.close()
                
            # Set Status and Start to zero after movement finish
            STAT_flag = "STAT0"
            while not RUN_flag == "":
                #print("Setting State to zero")
                pass
            START_flag = "START0"
            while not START_flag == "":
                #print("Setting Start condition to zero")
                pass
            time.sleep(1)
            
        elif Status == "2" and rob.is_program_running() != True: # FixB_1 Deburring
            try:        
                # Change Tool to Spindle
                Change_Tools(2)
                
                # Stop Spindle
                RUN_flag = "RUN0"
                while not RUN_flag == "":
                    #print("Stop Spindle")
                    pass
                
                #Set Rotary Table Position
                ROT_flag = "ROT4"
                while not ROT_flag == "":
                    pass
                
                # Change Tooling to Grinder
                Tooling_Change(1)
                time.sleep(0.5)
                                    
                if rob.get_digital_out(6) == True:  
                    # Set Spindle Speed
                    SPD_flag = "SPD2"
                    while not SPD_flag == "":
                        #print("Set Spindle Speed to 5000 rpm")
                        pass
                    
                    # Run Spindle
                    RUN_flag = "RUN1"
                    while not RUN_flag == "":
                        #print("Run Spindle")
                        pass
                    
                    # Wait until Spindle achieved 90% speed
                    while not STAB == "1":
                        pass
                    
                    # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                    rob.send_program(second_top_finishing.second_top_finishing())
                    time.sleep(5)
                    while rob.is_program_running():
                        #print("Fixture A Grinding Process Ongoing")
                        time.sleep(0.1)
                                        
                    if rob.get_digital_out(6) == True:  
                        # Change Tooling to Cutter
                        Tooling_Change(2)
                        time.sleep(0.5)
            
            except KeyboardInterrupt:
                arduino.flushInput()
                arduino.flushOutput
                arduino.close()
            
            # Set Status and Start to zero after movement finish
            STAT_flag = "STAT0"
            while not RUN_flag == "":
                #print("Setting State to zero")
                pass
            START_flag = "START0"
            while not START_flag == "":
                #print("Setting Start condition to zero")
                pass
            time.sleep(1)
            
        elif Status == "3" and rob.is_program_running() != True: # FixB_2 Deburring
            try:        
                # Change Tool to Spindle
                Change_Tools(2)
                
                if rob.get_digital_out(6) == True:  
                    # Set Spindle Speed
                    SPD_flag = "SPD4"
                    while not SPD_flag == "":
                        #print("Set Spindle Speed to 15000 rpm")
                        pass
                    
                    #Set Rotary Table Position
                    ROT_flag = "ROT1"
                    while not ROT_flag == "":
                        pass
                    
                    # Run Spindle
                    RUN_flag = "RUN1"
                    while not RUN_flag == "":
                        #print("Run Spindle")
                        pass
                    
                    # Wait until Spindle achieved 90% speed
                    while not STAB == "1":
                        pass
                    
                    # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                    rob.send_program(second_left_roughing.second_left_roughing())
                    time.sleep(5)
                    while rob.is_program_running():
                        #print("Fixture A Roughing Process Ongoing")
                        time.sleep(0.1)
                                        
                    if rob.get_digital_out(6) == True:  
                        # Stop Spindle
                        RUN_flag = "RUN0"
                        while not RUN_flag == "":
                            #print("Stop Spindle")
                            pass
                        
                        while not RUN != "0":
                            pass
                        
                        # Change Tooling to Grinder
                        Tooling_Change(1)
                        time.sleep(0.5)
                                            
                        if rob.get_digital_out(6) == True:  
                            # Set Spindle Speed
                            SPD_flag = "SPD2"
                            while not SPD_flag == "":
                                #print("Set Spindle Speed to 5000 rpm")
                                pass
                            
                            # Run Spindle
                            RUN_flag = "RUN1"
                            while not RUN_flag == "":
                                #print("Run Spindle")
                                pass
                            
                            # Wait until Spindle achieved 90% speed
                            while not STAB == "1":
                                pass
                            
                            # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                            rob.send_program(second_left_finishing.second_left_finishing())
                            time.sleep(5)
                            while rob.is_program_running():
                                #print("Fixture A Grinding Process Ongoing")
                                time.sleep(0.1)
                                                
                            if rob.get_digital_out(6) == True:  
                                # Stop Spindle
                                RUN_flag = "RUN0"
                                while not RUN_flag == "":
                                    #print("Stop Spindle")
                                    pass
                                
                                # Change Tooling to Cutter
                                Tooling_Change(2)
                                time.sleep(0.5)
                
            except KeyboardInterrupt:
                arduino.flushInput()
                arduino.flushOutput
                arduino.close()
            
            # Set Status and Start to zero after movement finish
            STAT_flag = "STAT0"
            while not RUN_flag == "":
                #print("Setting State to zero")
                pass
            START_flag = "START0"
            while not START_flag == "":
                #print("Setting Start condition to zero")
                pass
            time.sleep(1)
            
        elif Status == "4" and rob.is_program_running() != True: # FixB_3 Deburring
            try:        
                # Change Tool to Spindle
                Change_Tools(2)
                                    
                if rob.get_digital_out(6) == True:  
                    # Set Spindle Speed
                    SPD_flag = "SPD4"
                    while not SPD_flag == "":
                        #print("Set Spindle Speed to 15000 rpm")
                        pass
                    
                    #Set Rotary Table Position
                    ROT_flag = "ROT7"
                    while not ROT_flag == "":
                        pass
                    
                    # Run Spindle
                    RUN_flag = "RUN1"
                    while not RUN_flag == "":
                        #print("Run Spindle")
                        pass
                    
                    # Wait until Spindle achieved 90% speed
                    while not STAB == "1":
                        pass
                    
                    # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                    rob.send_program(second_right_roughing.second_right_roughing())
                    time.sleep(5)
                    while rob.is_program_running():
                        #print("Fixture A Roughing Process Ongoing")
                        time.sleep(0.1)
                                        
                    if rob.get_digital_out(6) == True:  
                        # Change Tooling to Grinder
                        Tooling_Change(1)
                        time.sleep(0.5)
                        
                        # Set Spindle Speed
                        SPD_flag = "SPD2"
                        while not SPD_flag == "":
                            #print("Set Spindle Speed to 5000 rpm")
                            pass
                        
                        # Run Spindle
                        RUN_flag = "RUN1"
                        while not RUN_flag == "":
                            #print("Run Spindle")
                            pass
                        
                        # Wait until Spindle achieved 90% speed
                        while not STAB == "1":
                            pass
                        
                        # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                        rob.send_program(second_right_finishing.second_right_finishing())
                        time.sleep(5)
                        while rob.is_program_running():
                            #print("Fixture A Grinding Process Ongoing")
                            time.sleep(0.1)
                                            
                        if rob.get_digital_out(6) == True:  
                            # Change Tooling to Cutter
                            Tooling_Change(2)
                            time.sleep(0.5)
            
            except KeyboardInterrupt:
                arduino.flushInput()
                arduino.flushOutput
                arduino.close()
            
            # Set Status and Start to zero after movement finish
            STAT_flag = "STAT0"
            while not RUN_flag == "":
                #print("Setting State to zero")
                pass
            START_flag = "START0"
            while not START_flag == "":
                #print("Setting Start condition to zero")
                pass
            time.sleep(1)
            
        elif Status == "5" and rob.is_program_running() != True: # Homing
            if TCP == "0100":
                # Stop Spindle
                RUN_flag = "RUN0"
                while not RUN_flag == "":
                    #print("Stop Spindle")
                    pass
                time.sleep(1)
            
            # Send Robot Program(If another program is send while a program is running the first program is aborded.)
            rob.send_program(Homing.Homing())
            time.sleep(3)
            while rob.is_program_running():
                time.sleep(0.1)
            
            # Set Status and Start to zero after movement finish
            STAT_flag = "STAT0"
            while not RUN_flag == "":
                #print("Setting State to zero")
                pass
            START_flag = "START0"
            while not START_flag == "":
                #print("Setting Start condition to zero")
                pass
            time.sleep(1)
            
        elif Status == "6" and rob.is_program_running() != True: # Tool Change to Gripper
            Change_Tools(1)
            
            # Set Status and Start to zero after movement finish
            STAT_flag = "STAT0"
            while not RUN_flag == "":
                #print("Setting State to zero")
                pass
            START_flag = "START0"
            while not START_flag == "":
                #print("Setting Start condition to zero")
                pass
            time.sleep(1)
            
        elif Status == "7" and rob.is_program_running() != True: # Tool Change to Spindle
            Change_Tools(2)
                
            # Set Status and Start to zero after movement finish
            STAT_flag = "STAT0"
            while not RUN_flag == "":
                #print("Setting State to zero")
                pass
            START_flag = "START0"
            while not START_flag == "":
                #print("Setting Start condition to zero")
                pass
            time.sleep(1)
            
        elif Status == "8" and rob.is_program_running() != True: # Tool Change to CMM
            Change_Tools(3)
                
            # Set Status and Start to zero after movement finish
            STAT_flag = "STAT0"
            while not RUN_flag == "":
                #print("Setting State to zero")
                pass
            START_flag = "START0"
            while not START_flag == "":
                #print("Setting Start condition to zero")
                pass
            time.sleep(1)
            
        elif Status == "9" and rob.is_program_running() != True: # All Auto
            DOOR_flag = "DOOR0"
            while not DOOR_flag == "":
                pass
            
            if Hanger[:2] == "11" or Hanger[:2] == "01" or Hanger[:2] == "10":
                try:
                    #Set Rotary Table Position
                    ROT_flag = "ROT4"
                    while not ROT_flag == "":
                        pass
                    
                    # Change Tool to Gripper
                    Change_Tools(1)
                    time.sleep(0.5)
                    
                    if rob.get_digital_out(6) == True:                      
                        # Load Hanger for OP1
                        if Load_Hanger():
                            # Change Tool to Spindle
                            Change_Tools(2)
                            time.sleep(0.5)
                                                
                            if rob.get_digital_out(6) == True:  
                                if TCP == "0100":
                                    # Set Spindle Speed
                                    SPD_flag = "SPD4"
                                    while not SPD_flag == "":
                                        #print("Set Spindle Speed to 15000 rpm")
                                        pass
                                    
                                    # Run Spindle
                                    RUN_flag = "RUN1"
                                    while not RUN_flag == "":
                                        #print("Run Spindle")
                                        pass
                                    
                                    # Wait until Spindle achieved 90% speed
                                    while not STAB == "1":
                                        pass
                                    
                                    # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                                    rob.send_program(first_roughing.first_roughing())
                                    time.sleep(5)
                                    while rob.is_program_running():
                                        #print("Fixture A Roughing Process Ongoing")
                                        time.sleep(0.1)
                                        
                                    if rob.get_digital_out(6) == True:
                                        # Change Tooling to Grinder
                                        Tooling_Change(1)
                                        time.sleep(0.5)
                                        
                                        if rob.get_digital_out(6) == True:
                                            # Set Spindle Speed
                                            SPD_flag = "SPD2"
                                            while not SPD_flag == "":
                                                #print("Set Spindle Speed to 5000 rpm")
                                                pass
                                            
                                            # Run Spindle
                                            RUN_flag = "RUN1"
                                            while not RUN_flag == "":
                                                #print("Run Spindle")
                                                pass
                                            
                                            # Wait until Spindle achieved 90% speed
                                            while not STAB == "1":
                                                pass
                                            
                                            # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                                            rob.send_program(first_finishing.first_finishing())
                                            time.sleep(5)
                                            while rob.is_program_running():
                                                #print("Fixture A Grinding Process Ongoing")
                                                time.sleep(0.1)
                                                
                                            if rob.get_digital_out(6) == True:                                
                                                # Stop Spindle
                                                RUN_flag = "RUN0"
                                                while not RUN_flag == "":
                                                    #print("Stop Spindle")
                                                    pass
                                                
                                                while not RUN != "0":
                                                    pass
                                                
                                                # Change Tool to Gripper
                                                Change_Tools(1)
                                                time.sleep(0.5)
                                                                    
                                                if rob.get_digital_out(6) == True:  
                                                    # From OP1 to OP2
                                                    Motion_Between_OP(1)
                                                    time.sleep(0.5)
                                                                        
                                                    if rob.get_digital_out(6) == True:  
                                                        # Change Tool to Spindle
                                                        Change_Tools(2)
                                                        time.sleep(0.5)
                                                                            
                                                        if rob.get_digital_out(6) == True:  
                                                            # Set Spindle Speed
                                                            SPD_flag = "SPD2"
                                                            while not SPD_flag == "":
                                                                #print("Set Spindle Speed to 5000 rpm")
                                                                pass
                                                            time.sleep(1)
                                                            
                                                            # Run Spindle
                                                            RUN_flag = "RUN1"
                                                            while not RUN_flag == "":
                                                                #print("Run Spindle")
                                                                pass
                                                            
                                                            # Wait until Spindle achieved 90% speed
                                                            while not STAB == "1":
                                                                pass
                                                            
                                                            # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                                                            rob.send_program(second_top_finishing.second_top_finishing())
                                                            time.sleep(5)
                                                            while rob.is_program_running():
                                                                #print("Fixture A Grinding Process Ongoing")
                                                                time.sleep(0.1)
                                                                
                                                            if rob.get_digital_out(6) == True:                                    
                                                                # Stop Spindle
                                                                RUN_flag = "RUN0"
                                                                while not RUN_flag == "":
                                                                    #print("Stop Spindle")
                                                                    pass
                                                                
                                                                while not RUN != "0":
                                                                    pass
                                                                
                                                                # Change Tooling to Cutter
                                                                Tooling_Change(2)
                                                                time.sleep(0.5)
                                                               
                                                                                    
                                                                if rob.get_digital_out(6) == True:  
                                                                    # Set Spindle Speed
                                                                    SPD_flag = "SPD4"
                                                                    while not SPD_flag == "":
                                                                        #print("Set Spindle Speed to 15000 rpm")
                                                                        pass
                                                                    
                                                                    #Set Rotary Table Position
                                                                    ROT_flag = "ROT1"
                                                                    while not ROT_flag == "":
                                                                        pass
                                                                    
                                                                    # Run Spindle
                                                                    RUN_flag = "RUN1"
                                                                    while not RUN_flag == "":
                                                                        #print("Run Spindle")
                                                                        pass
                                                                    
                                                                    # Wait until Spindle achieved 90% speed
                                                                    while not STAB == "1":
                                                                        pass
                                                                    
                                                                    # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                                                                    rob.send_program(second_left_roughing.second_left_roughing())
                                                                    time.sleep(5)
                                                                    while rob.is_program_running():
                                                                        #print("Fixture A Roughing Process Ongoing")
                                                                        time.sleep(0.1)
                                                                        
                                                                    if rob.get_digital_out(6) == True:
                                                                        #Set Rotary Table Position
                                                                        ROT_flag = "ROT7"
                                                                        while not ROT_flag == "":
                                                                            pass
                                                                        time.sleep(1)
                                                                        
                                                                        # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                                                                        rob.send_program(second_right_roughing.second_right_roughing())
                                                                        time.sleep(5)
                                                                        while rob.is_program_running():
                                                                            #print("Fixture A Roughing Process Ongoing")
                                                                            time.sleep(0.1)
                                                                            
                                                                        if rob.get_digital_out(6) == True:
                                                                            # Stop Spindle
                                                                            RUN_flag = "RUN0"
                                                                            while not RUN_flag == "":
                                                                                #print("Stop Spindle")
                                                                                pass
                                                                            
                                                                            while not RUN != "0":
                                                                                pass
                                                                            
                                                                            # Change Tooling to Grinder
                                                                            Tooling_Change(1)
                                                                            time.sleep(0.5)
                                                                            
                                                                                            
                                                                            if rob.get_digital_out(6) == True:      
                                                                                # Set Spindle Speed
                                                                                SPD_flag = "SPD2"
                                                                                while not SPD_flag == "":
                                                                                    #print("Set Spindle Speed to 5000 rpm")
                                                                                    pass
                                                                                
                                                                                # Run Spindle
                                                                                RUN_flag = "RUN1"
                                                                                while not RUN_flag == "":
                                                                                    #print("Run Spindle")
                                                                                    pass
                                                                                
                                                                                # Wait until Spindle achieved 90% speed
                                                                                while not STAB == "1":
                                                                                    pass
                                                                                
                                                                                # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                                                                                rob.send_program(second_right_finishing.second_right_finishing())
                                                                                time.sleep(5)
                                                                                while rob.is_program_running():
                                                                                    #print("Fixture A Grinding Process Ongoing")
                                                                                    time.sleep(0.1)
                                                                                    
                                                                                if rob.get_digital_out(6) == True:                                                
                                                                                    #Set Rotary Table Position
                                                                                    ROT_flag = "ROT1"
                                                                                    while not ROT_flag == "":
                                                                                        pass
                                                                                    time.sleep(1)
                                                                                    
                                                                                    # Send Robot Program(If another program is send while a program is running the first program is aborded.)
                                                                                    rob.send_program(second_left_finishing.second_left_finishing())
                                                                                    time.sleep(5)
                                                                                    while rob.is_program_running():
                                                                                        #print("Fixture A Grinding Process Ongoing")
                                                                                        time.sleep(0.1)
                                                                                        
                                                                                    if rob.get_digital_out(6) == True:  
                                                                                        # Stop Spindle
                                                                                        RUN_flag = "RUN0"
                                                                                        while not RUN_flag == "":
                                                                                            #print("Stop Spindle")
                                                                                            pass
                                                                                        
                                                                                        #Set Rotary Table Position
                                                                                        ROT_flag = "ROT4"
                                                                                        while not ROT_flag == "":
                                                                                            pass
                                                                                        
                                                                                        # Change Tooling to Cutter
                                                                                        Tooling_Change(2)
                                                                                        time.sleep(0.5)
                                                                                                            
                                                                                        if rob.get_digital_out(6) == True:  
                                                                                            # Change Tool to Gripper
                                                                                            Change_Tools(1)
                                                                                            time.sleep(0.5)
                                                                                                                    
                                                                                            if rob.get_digital_out(6) == True:  
                                                                                                # Unload Hanger from OP2
                                                                                                Unload_Hanger()
                                                                                                time.sleep(0.5)
                    
                except KeyboardInterrupt:
                    arduino.flushInput()
                    arduino.flushOutput
                    arduino.close()
                
            DOOR_flag = "DOOR1"
            while not DOOR_flag == "":
                pass
            
            # Set Status and Start to zero after movement finish
            STAT_flag = "STAT0"
            while not RUN_flag == "":
                #print("Setting State to zero")
                pass
            START_flag = "START0"
            while not START_flag == "":
                #print("Setting Start condition to zero")
                pass
            time.sleep(1)
            
except KeyboardInterrupt:
    # All End
    Flag = True
    WriteReadThread.join()
    arduino.flushInput
    arduino.flushOutput
    arduino.close()
    rob.close()