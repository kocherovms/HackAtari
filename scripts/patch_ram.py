import os
import argparse
import numpy as np
import pickle as pkl

parser = argparse.ArgumentParser(description='RAM patcher')
parser.add_argument('fname', type=str)
parser.add_argument('--last_life', action='store_true')
parser.add_argument('--reset_score', action='store_true')
parser.add_argument('--full_igloo', action='store_true')
parser.add_argument('--temperature', type=int)
parser.add_argument('--igloo', type=int)
parser.add_argument('--bailey', type=str)

args = parser.parse_args()
mods = []

with open(args.fname, 'rb') as f:
    ram = pkl.load(f)
    print(f'RAM loaded from "{args.fname}"')

    if args.last_life:
        ram[76] = 0
        mods += ['last_life']

    if args.reset_score:
        ram[73]=0
        ram[74]=0
        mods += ['reset_score']

    if args.full_igloo:
        ram[77]=15
        mods += ['full_igloo']

if mods:
    kern, ext = os.path.splitext(args.fname)
    ext = ext.lstrip('.')
    fname = f'{kern}+{'+'.join(mods)}.{ext}'
    
    with open(fname, 'wb') as f:
        pkl.dump(ram, f)
        print(f'Patched RAM saved to "{fname}"')
