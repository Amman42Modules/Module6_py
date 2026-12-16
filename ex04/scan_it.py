#!/usr/bin/env python3

import sys
import re

num = 0


if len(sys.argv) != 3:
    print("none")
    exit()
else:
    goal = sys.argv[1]
    text = sys.argv[2]
    result = re.findall(goal, text)
    if len(result)>0:
        print(len(result))
    else:
        print("none")





