# -*- coding: utf-8 -*-
"""
Created on Mon Jun 21 15:01:39 2021

@author: Administrator Hao
"""

import re

#FILENAME = "first_finishing.urp"
#FILENAME = "first_roughing.urp"
#FILENAME = "second_left_finishing.urp"
#FILENAME = "second_left_roughing.urp"
#FILENAME = "second_left_roughing_test.urp"
#FILENAME = "second_right_finishing.urp"
#FILENAME = "second_right_roughing.urp"
FILENAME = "second_right_roughing_t.urp"
#FILENAME = "second_top_finishing.urp"

#FILENAME = "Hanger1_to_op1.script"
#FILENAME = "Hanger1_to_op2.script"
#FILENAME = "Hanger2_to_op1.script"
#FILENAME = "Hanger2_to_op2.script"
#FILENAME = "Hanger3_to_op1.script"
#FILENAME = "Hanger3_to_op2.script"
#FILENAME = "Hanger4_to_op1.script"
#FILENAME = "Hanger4_to_op2.script"

#FILENAME = "op2_to_Hanger1.script"
#FILENAME = "op2_to_Hanger2.script"
#FILENAME = "op2_to_Hanger3.script"
#FILENAME = "op2_to_Hanger4.script"

#FILENAME = "op1_to_op2.script"
#FILENAME = "op2_to_op1.script"

#FILENAME = "1to2.script"
#FILENAME = "1to3.script"
#FILENAME = "2to1.script"
#FILENAME = "2to3.script"
#FILENAME = "3to1.script"
#FILENAME = "3to2.script"

#FILENAME = "milling2wheel.script"
#FILENAME = "wheel2milling.script"
#FILENAME = "1to2.script"


pattern = re.compile("move.+")


with open(FILENAME,'r') as  file:
    lines = [line.rstrip('\n') for line in file]

for line in lines:
    result=pattern.search(line)

    # if no pattern was found, search outputs None

    if result is not None : 
        result = "us.add_line_to_program('" + result.group(0) + "')"
        print(result)