#!/usr/bin/python

"""Python Script to get the Track, Artist and Album from iTunes."""

from ScriptingBridge import SBApplication


def track_info(a):
    return {"name": a.name(), "artist": a.artist(), "album": a.album()}


if __name__ == "__main__":
    iTunes = SBApplication.applicationWithBundleIdentifier_("com.apple.iTunes")
    if iTunes.isRunning():
        d = track_info(iTunes.currentTrack())
        if (d["name"] and d["artist"] and d["album"]) is None:
            print(d["name"] and d["artist"] and d["album"])

        else:
            print(f"Track\t:: {d['name']}")
            print(f"Artist\t:: {d['artist']}")
            print(f"Album\t:: {d['album']}")
    else:
        print("iTunes is closed")
