# -*- coding: utf-8 -*-
"""
Created on Tue Nov 30 13:41:28 2021

@author: Administrator
"""

import urx
import time
import Test20211108

rob = urx.Robot("192.168.0.30")
time.sleep(5)
print(rob.is_program_running())
time.sleep(0.1)
rob.send_program(Test20211108.Test())

try:
    count = 0
    while True:
            time.sleep(count)
            print(rob.is_program_running())
            count += 1
            if count >= 4:
                break
    rob.close()
except KeyboardInterrupt:
    rob.close()