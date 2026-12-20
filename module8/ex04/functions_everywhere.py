#!/usr/bin/env python3
import sys

def shrink (s=None):
    print(s[:8])

def enlarge(s):
    print(s + 'Z' * (8 - len(s)))
        
if len(sys.argv) == 1:
    print("none")
else:
    for s in sys.argv[1:]:
        if len(s) > 8:
            shrink(s)
        elif len(s) < 8:
            enlarge(s)
        else:
            print(s)

