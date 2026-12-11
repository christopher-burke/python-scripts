#!/usr/bin/env python3

"""Nameo main."""

from cb_scripts.nameo.caller import BingoCaller

if __name__ == "__main__":
    caller = BingoCaller()
    caller.call()
