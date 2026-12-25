#!/usr/bin/env python3
"""pavebs: bags of bedding sand under paving."""
import sys
from math import ceil


def calc(a, b, c):
    """Arguments: area_m2, depth_cm, bag_kg."""
    return ceil(a*b*16/c)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: pavebs.py area_m2 depth_cm bag_kg")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "bags")
