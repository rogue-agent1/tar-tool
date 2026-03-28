#!/usr/bin/env python3
"""tar_tool - Create, extract, and list tar archives."""
import sys, tarfile, os

def fmt(b):
    for u in ['B','KB','MB','GB']:
        if b < 1024: return f"{b:.1f}{u}"
        b /= 1024

def create(archive, files, compress='gz'):
    mode = f'w:{compress}' if compress else 'w'
    with tarfile.open(archive, mode) as tf:
        for f in files:
            tf.add(f)
            print(f"  + {f}")
    print(f"\nCreated {archive} ({fmt(os.path.getsize(archive))})")

def extract(archive, dest='.'):
    with tarfile.open(archive) as tf:
        tf.extractall(dest)
        print(f"Extracted {len(tf.getnames())} items to {dest}")

def ls(archive):
    with tarfile.open(archive) as tf:
        total = 0
        for m in tf.getmembers():
            icon = '📁' if m.isdir() else '📄'
            print(f"  {icon} {fmt(m.size):>10} {m.name}")
            total += m.size
        print(f"\n  {len(tf.getnames())} items, {fmt(total)} uncompressed")

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage:\n  tar_tool.py create ARCHIVE FILES... [--no-compress]\n  tar_tool.py extract ARCHIVE [DEST]\n  tar_tool.py list ARCHIVE"); return
    if args[0] in ('c','create'):
        compress = '' if '--no-compress' in args else 'gz'
        create(args[1], args[2:], compress)
    elif args[0] in ('x','extract'):
        extract(args[1], args[2] if len(args)>2 else '.')
    elif args[0] in ('l','list','ls'):
        ls(args[1])

if __name__ == '__main__': main()
