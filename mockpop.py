#!/usr/bin/env python3
import argparse
import csv
import random
import re
import string
import sys

WILDCARD_PATTERN = re.compile(r'<<|>>|<(rnd|num|ltr)(\d+)>|<w(\d+)>')


def load_wordlist(path):
    try:
        with open(path) as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: wordlist file not found: {path}", file=sys.stderr)
        sys.exit(1)


def resolve_wildcards(template, wordlists):
    def replace(match):
        text = match.group(0)
        if text == '<<':
            return '<'
        if text == '>>':
            return '>'
        if match.group(3) is not None:
            return random.choice(wordlists[int(match.group(3))])
        kind = match.group(1)
        n = int(match.group(2))
        if kind == 'rnd':
            return ''.join(random.choices(string.ascii_lowercase + string.digits, k=n))
        if kind == 'num':
            return ''.join(random.choices(string.digits, k=n))
        if kind == 'ltr':
            return ''.join(random.choices(string.ascii_lowercase, k=n))
    return WILDCARD_PATTERN.sub(replace, template)


def main():
    parser = argparse.ArgumentParser(
        prog='mockpop',
        description='Generate CSV files with mock data.',
        add_help=False
    )
    parser.add_argument('-h', '--header', required=True,
                        help='Comma-separated column names')
    parser.add_argument('-r', '--rows', type=int, required=True,
                        help='Number of data rows to generate')
    parser.add_argument('-b', '--body', required=True,
                        help='Comma-separated column templates')
    parser.add_argument('-o', '--output',
                        help='Output file path (default: stdout)')
    parser.add_argument('--help', action='help',
                        help='Show this help message and exit')
    args, remaining = parser.parse_known_args()

    # Parse -wN flags from remaining arguments
    wordlists = {}
    i = 0
    while i < len(remaining):
        m = re.match(r'^-w(\d+)$', remaining[i])
        if m:
            n = int(m.group(1))
            if i + 1 >= len(remaining):
                print(f"Error: -w{n} requires a path argument.", file=sys.stderr)
                sys.exit(1)
            wordlists[n] = load_wordlist(remaining[i + 1])
            i += 2
        else:
            print(f"Error: unrecognized argument: {remaining[i]}", file=sys.stderr)
            sys.exit(1)

    headers = args.header.split(',')
    templates = args.body.split(',')

    if len(headers) != len(templates):
        print(
            f"Error: {len(headers)} header column(s) but {len(templates)} body template(s). "
            "These must match.",
            file=sys.stderr
        )
        sys.exit(1)

    used = set(int(m.group(3)) for m in WILDCARD_PATTERN.finditer(args.body) if m.group(3) is not None)
    for n in used:
        if n not in wordlists:
            print(f"Error: <w{n}> used but -w{n} not provided.", file=sys.stderr)
            sys.exit(1)

    if args.output:
        out = open(args.output, 'w', newline='')
    else:
        out = sys.stdout

    try:
        writer = csv.writer(out)
        writer.writerow(headers)
        for _ in range(args.rows):
            writer.writerow([resolve_wildcards(t, wordlists) for t in templates])
    finally:
        if args.output:
            out.close()


if __name__ == '__main__':
    main()
