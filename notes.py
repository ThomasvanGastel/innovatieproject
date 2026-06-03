#!/usr/bin/env python3
"""
notes.py – CLI Notes Manager
Usage: python notes.py <command> [options]
"""

import sys
from cli import parse_and_run


def main():
    parse_and_run(sys.argv[1:])


if __name__ == "__main__":
    main()
