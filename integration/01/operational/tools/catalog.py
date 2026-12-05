#!/usr/bin/env python3
"""Discover the twelve canonical nuclei; selection remains situated agent judgment."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--engine', choices=['creative', 'realization'])
    parser.add_argument('--skill')
    parser.add_argument('--read', action='store_true', help='Read one exact nucleus, selected with --skill')
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args()
    root = args.root.resolve()
    catalog = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))
    entries = [item for item in catalog['skills']
               if (not args.engine or item['engine'] == args.engine)
               and (not args.skill or item['name'] == args.skill)]
    if not entries:
        parser.error('No exact specialization matches; use the complete catalog to discover its name.')
    if args.read and (not args.skill or len(entries) != 1):
        parser.error('--read requires one exact --skill')
    for item in entries:
        target = (root / item['path']).resolve()
        if not target.is_relative_to(root) or not target.is_file():
            parser.error('Unavailable or unsafe canonical path: ' + item['path'])
    if args.read:
        print((root / entries[0]['path']).read_text(encoding='utf-8'))
    elif args.json:
        print(json.dumps(entries, ensure_ascii=False, indent=2))
    else:
        for item in entries:
            print(f"{item['engine']} · {item['name']}\n  {item['contribution_question']}\n  {item['path']}\n")
        print('Availability and lookup are not proof of intellectual use or native activation.')


if __name__ == '__main__':
    main()
