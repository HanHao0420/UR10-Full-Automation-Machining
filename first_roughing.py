# -*- coding: utf-8 -*-
"""
Created on Mon Jun 21 16:03:29 2021

@author: Administrator Hao
"""

from urx.urscript import URScript

def first_roughing():
    
    us = URScript()
    
    us.add_line_to_program('set_digital_out(6,False)')
    
    us.add_line_to_program('set_digital_out(2,False)')
    us.add_line_to_program('set_digital_out(1,True)')
    
    us.add_line_to_program('Frame_1 = p[0.599374, -0.171443, 0.239267, 0.000000, 0.000000, 0.000000]')
    us.add_line_to_program('set_tcp(p[-1.4000000000000001E-4,0.12516,0.15418,-1.212,-1.2078,-1.2129])')
    
    us.add_line_to_program('movej([0.000000, -1.570796, -1.570796, -3.141593, -1.570796, 3.141593], a=0.5236, v=0.5236, r=0.001)')
    us.add_line_to_program('movej(get_inverse_kin(pose_trans(Frame_1, p[0.060113, 0.020083, 0.042460, 2.087412, 0.000000, 0.126441]), [0.275744, -1.355489, -2.317222, -2.518615, -1.349162, 2.071263]), a=0.5236, v=0.5236, r=0.001)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.060557, 0.021583, 0.039900, 2.087412, 0.000000, 0.126441]), a=0.1, v=0.01, r=0.001)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.063513, 0.021585, 0.040414, 2.087412, 0.000000, 0.126441]), a=0.1, v=0.01, r=0.001)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.066690, 0.021587, 0.040966, 2.088483, 0.000000, 0.116298]), a=0.1, v=0.01, r=0.001)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.066246, 0.020087, 0.043526, 2.088483, 0.000000, 0.116298]), a=0.1, v=0.01, r=0.001)')
    us.add_line_to_program('movej(get_inverse_kin(pose_trans(Frame_1, p[0.077765, 0.019995, 0.045366, 2.090606, 0.000000, 0.088148]), [0.271082, -1.390618, -2.269681, -2.558920, -1.337287, 2.079979]), a=0.5236, v=0.5236, r=0.001)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.078111, 0.021494, 0.042790, 2.090606, 0.000000, 0.088148]), a=0.1, v=0.01, r=0.001)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.091163, 0.021455, 0.044245, 2.091851, 0.000000, 0.058948]), a=0.1, v=0.01, r=0.001)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.104266, 0.021416, 0.045149, 2.093111, 0.000000, 0.029744]), a=0.1, v=0.01, r=0.001)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.117395, 0.021375, 0.045501, 2.094384, 0.000000, 0.000561]), a=0.1, v=0.01, r=0.001)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.130527, 0.021336, 0.045307, 2.093393, 0.000000, -0.028643]), a=0.1, v=0.01, r=0.001)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.143640, 0.021297, 0.044561, 2.092414, 0.000000, -0.057866]), a=0.1, v=0.01, r=0.001)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.156709, 0.021256, 0.043265, 2.091450, 0.000000, -0.087083]), a=0.1, v=0.01, r=0.001)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.157015, 0.019755, 0.045844, 2.091450, 0.000000, -0.087083]), a=0.1, v=0.01, r=0.001)')
    us.add_line_to_program('movej(get_inverse_kin(pose_trans(Frame_1, p[0.168628, 0.019987, 0.044137, 2.089075, 0.000000, -0.110362]), [0.251890, -1.584386, -2.029224, -2.753095, -1.274479, 2.117738]), a=0.5236, v=0.5236, r=0.001)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.168206, 0.021487, 0.041573, 2.089075, 0.000000, -0.110362]), a=0.1, v=0.01, r=0.001)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.171388, 0.021485, 0.041048, 2.088057, 0.000000, -0.120514]), a=0.1, v=0.01, r=0.001)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.174348, 0.021483, 0.040560, 2.088057, 0.000000, -0.120514]), a=0.1, v=0.01, r=0.001)')
    us.add_line_to_program('movel(pose_trans(Frame_1, p[0.174770, 0.019983, 0.043123, 2.088057, 0.000000, -0.120514]), a=0.1, v=0.01, r=0.001)')
    us.add_line_to_program('movej([0.000000, -1.570796, -1.570796, -3.141593, -1.570796, 3.141593], a=0.5236, v=0.5236, r=0.001)')
    
    us.add_line_to_program('set_digital_out(1,False)')
    us.add_line_to_program('set_digital_out(2,True)')
    
    us.add_line_to_program('set_digital_out(6,True)')
    
    return us()