# pavebs

Clock page CLK2612251600A, published 2026-12-25 16:00 UTC.

pavebs is one small Python file that works out the bags of bedding sand under paving. It needs Python 3 and nothing else.

## Terminal session

The same calls as typed in a terminal:

```console
$ python3 pavebs.py 3 2 25
4 bags
$ python3 pavebs.py 3 3 25
6 bags
$ python3 pavebs.py 3 4 25
8 bags
$ python3 pavebs.py 3 5 25
10 bags
$ python3 pavebs.py 3 6 25
12 bags
$ python3 pavebs.py 6 2 25
8 bags
$ python3 pavebs.py 6 3 25
12 bags
$ python3 pavebs.py 6 4 25
16 bags
$ python3 pavebs.py 6 5 25
20 bags
$ python3 pavebs.py 6 6 25
24 bags
$ python3 pavebs.py 10 2 25
13 bags
$ python3 pavebs.py 10 3 25
20 bags
$ python3 pavebs.py 10 4 25
26 bags
$ python3 pavebs.py 10 5 25
32 bags
$ python3 pavebs.py 10 6 25
39 bags
$ python3 pavebs.py 15 2 25
20 bags
$ python3 pavebs.py 15 3 25
29 bags
$ python3 pavebs.py 15 4 25
39 bags
$ python3 pavebs.py 15 5 25
48 bags
$ python3 pavebs.py 15 6 25
58 bags
$ python3 pavebs.py 24 2 25
31 bags
$ python3 pavebs.py 24 3 25
47 bags
$ python3 pavebs.py 24 4 25
62 bags
$ python3 pavebs.py 24 5 25
77 bags
$ python3 pavebs.py 24 6 25
93 bags
$ python3 pavebs.py 40 2 25
52 bags
$ python3 pavebs.py 40 3 25
77 bags
$ python3 pavebs.py 40 4 25
103 bags
$ python3 pavebs.py 40 5 25
128 bags
$ python3 pavebs.py 40 6 25
154 bags
```

## Source

```python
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
```
## As a module

```python
>>> from pavebs import calc
>>> calc(10, 4, 25)
'26'
```

## Errors

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Worked values

Every row below was printed by the script itself, with bag_kg fixed at 25.

| area_m2 | depth_cm | result |
|---|---|---|
| 3 | 2 | 4 bags |
| 3 | 3 | 6 bags |
| 3 | 4 | 8 bags |
| 3 | 5 | 10 bags |
| 3 | 6 | 12 bags |
| 6 | 2 | 8 bags |
| 6 | 3 | 12 bags |
| 6 | 4 | 16 bags |
| 6 | 5 | 20 bags |
| 6 | 6 | 24 bags |
| 10 | 2 | 13 bags |
| 10 | 3 | 20 bags |
| 10 | 4 | 26 bags |
| 10 | 5 | 32 bags |
| 10 | 6 | 39 bags |
| 15 | 2 | 20 bags |
| 15 | 3 | 29 bags |
| 15 | 4 | 39 bags |
| 15 | 5 | 48 bags |
| 15 | 6 | 58 bags |
| 24 | 2 | 31 bags |
| 24 | 3 | 47 bags |
| 24 | 4 | 62 bags |
| 24 | 5 | 77 bags |
| 24 | 6 | 93 bags |
| 40 | 2 | 52 bags |
| 40 | 3 | 77 bags |
| 40 | 4 | 103 bags |
| 40 | 5 | 128 bags |
| 40 | 6 | 154 bags |

## Assumptions

Dry sharp sand is taken at 1600 kilograms per cubic metre. Compaction eats some depth, so round up.

## Running

```sh
python3 pavebs.py 10 4 25
```

Output:

```
26 bags
```

The arguments, in order, are area_m2, depth_cm, bag_kg. All of them are plain numbers.

