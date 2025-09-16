# -*- coding: utf-8 -*-
"""
Created on Mon Dec  6 15:11:38 2021

@author: Administrator Hao
"""

from urx.urscript import URScript

def Homing():
    
    us = URScript()
    
    us.add_line_to_program('set_digital_out(6,False)')
    
    us.add_line_to_program('set_digital_out(2,False)')
    us.add_line_to_program('set_digital_out(1,True)')
    
    us.add_line_to_program('movej([0.000000, -1.570796, -1.570796, -3.141593, -1.570796, 3.141593], a=0.5236, v=0.5236, r=0.001)')
    
    us.add_line_to_program('set_digital_out(1,False)')
    us.add_line_to_program('set_digital_out(2,True)')
    
    us.add_line_to_program('set_digital_out(6,True)')
    
    return us()