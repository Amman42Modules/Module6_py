#!/usr/bin/env python3

from sys import argv

def downcase_it(s):
    return s.lower()

if len(argv) < 2:
    print("none")
    exit()

for i in argv:
    print(downcase_it(i))

