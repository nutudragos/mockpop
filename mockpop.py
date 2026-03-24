#!/usr/bin/env python3
import argparse
import csv
import random
import re
import string
import sys

WILDCARD_PATTERN = re.compile(r'<<|>>|<(rnd|num|ltr)(\d+)>|<word>')


def resolve_wildcards(template, words):
    def replace(match):
        text = match.group(0)
        if text == '<<':
            return '<'
        if text == '>>':
            return '>'
        if text == '<word>':
            return random.choice(words)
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
    parser.add_argument('-w', '--wordlist',
                        help='Path to wordlist file (required when using <word>)')
    parser.add_argument('-o', '--output',
                        help='Output file path (default: stdout)')
    parser.add_argument('--help', action='help',
                        help='Show this help message and exit')
    args = parser.parse_args()

    headers = args.header.split(',')
    templates = args.body.split(',')

    if len(headers) != len(templates):
        print(
            f"Error: {len(headers)} header column(s) but {len(templates)} body template(s). "
            "These must match.",
            file=sys.stderr
        )
        sys.exit(1)

    if '<word>' in args.body and not args.wordlist:
        print(
            "Warning: <word> wildcard used but no wordlist provided. "
            "Use -w to specify a wordlist file.",
            file=sys.stderr
        )
        sys.exit(1)

    words = []
    if args.wordlist:
        try:
            with open(args.wordlist) as f:
                words = [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            print(f"Error: wordlist file not found: {args.wordlist}", file=sys.stderr)
            sys.exit(1)

    if args.output:
        out = open(args.output, 'w', newline='')
    else:
        out = sys.stdout

    try:
        writer = csv.writer(out)
        writer.writerow(headers)
        for _ in range(args.rows):
            writer.writerow([resolve_wildcards(t, words) for t in templates])
    finally:
        if args.output:
            out.close()


if __name__ == '__main__':
    main()
