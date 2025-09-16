# -*- coding: utf-8 -*-
"""
Created on Mon Nov  8 11:52:23 2021

@author: Administrator
"""

#import urx
from urx.urscript import URScript

def Test():
    #rob = urx.Robot("192.168.0.30")
    
    us = URScript()
    us.add_line_to_program('set_digital_out(2,False)')
    us.add_line_to_program('set_digital_out(1,True)')
        
    us.add_line_to_program('Frame_1 = p[0.000000, 0.000000, 0.000000, 0.000000, 0.000000, 0.000000]')
    us.add_line_to_program('set_tcp(p[-0.000271, 0.125357, 0.153929, -1.205032, -1.212627, -1.207141])')
    
    us.add_line_to_program('movej([0.000000, -1.570796, -1.570796, -3.141593, -1.570796, 3.141593], a=0.5236, v=0.5236, r=0.002)')
    us.add_line_to_program('movej(get_inverse_kin(pose_trans(Frame_1, p[0.392500, 0.001300, 0.165053, 1.997621, 1.393454, -0.577187]), [0.309883, -1.301434, -2.253672, -3.623768, -2.125477, 2.227182]), a=0.5236, v=0.5236, r=0.002)')
    us.add_line_to_program('movej(get_inverse_kin(pose_trans(Frame_1, p[0.392500, -0.005771, 0.157982, 1.997621, 1.393454, -0.577187]), [0.284941, -1.314113, -2.260585, -3.616510, -2.140946, 2.204053]), a=0.5236, v=0.5236, r=0.002)')
    us.add_line_to_program('movej(get_inverse_kin(pose_trans(Frame_1, p[0.392500, -0.034056, 0.129698, 1.997621, 1.393454, -0.577187]), [0.185574, -1.372245, -2.283903, -3.589786, -2.199974, 2.107180]), a=0.5236, v=0.5236, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.392500, -0.044662, 0.119091, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.392414, -0.043739, 0.118168, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.392159, -0.042832, 0.117261, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.391739, -0.041956, 0.116385, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.391160, -0.041127, 0.115556, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.390434, -0.040358, 0.114787, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.389571, -0.039662, 0.114091, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.388588, -0.039052, 0.113481, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.387500, -0.038539, 0.112967, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.386327, -0.038129, 0.112558, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.385088, -0.037832, 0.112261, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.383805, -0.037652, 0.112081, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.382500, -0.037591, 0.112020, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.332500, -0.037591, 0.112020, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.331195, -0.037652, 0.112081, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.329912, -0.037832, 0.112261, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.328673, -0.038129, 0.112558, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.327500, -0.038539, 0.112967, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.326412, -0.039052, 0.113481, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.325429, -0.039662, 0.114091, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.324566, -0.040358, 0.114787, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.323840, -0.041127, 0.115556, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.323261, -0.041956, 0.116385, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.322841, -0.042832, 0.117261, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.322586, -0.043739, 0.118168, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.322500, -0.044662, 0.119091, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.322500, -0.034056, 0.129698, 1.997621, 1.393454, -0.577187]), a=0.1, v=0.005, r=0.002)')
    us.add_line_to_program('movej(get_inverse_kin(pose_trans(Frame_1, p[0.322500, -0.005771, 0.157982, 1.997621, 1.393454, -0.577187]), [0.384637, -1.134966, -2.361404, -3.648699, -2.077757, 2.293922]), a=0.5236, v=0.5236, r=0.002)')
    us.add_line_to_program('movej(get_inverse_kin(pose_trans(Frame_1, p[0.322500, 0.001300, 0.165053, 1.997621, 1.393454, -0.577187]), [0.419242, -1.119848, -2.353711, -3.657394, -2.055043, 2.323600]), a=0.5236, v=0.5236, r=0.002)')
    us.add_line_to_program('movej([0.000000, -1.570796, -1.570796, -3.141593, -1.570796, 3.141593], a=0.5236, v=0.5236, r=0.002)')
    
    us.add_line_to_program('set_digital_out(1,False)')
    us.add_line_to_program('set_digital_out(2,True)')
    
    #rob.send_program(us())
    
    #rob.close()
    return us()
