#!/usr/bin/env python3


"""YouTube utilities.

Using the YouTube URL:
* Get the YouTube Title
* Get the YouTube Shortened URL
"""

import re
import subprocess
import sys

import requests
from bs4 import BeautifulSoup


def video_id(url: str) -> str:
    """Return the YouTube Video Id from URL."""
    REGEX = "(?:https:\\/\\/www.youtube.com\\/watch\\?v=|https:\\/\\/youtu.be\\/)([^&\n\r]*)"
    youtube_id = re.match(REGEX, url, re.I | re.M)
    try:
        return f"{youtube_id.group(1)}"
    except AttributeError as err:
        raise ValueError("Not a valid YouTube url.") from err


def title(url: str) -> str:
    """Return the title of the YouTube video."""
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    return soup.find("title").text


def shorten_url(youtube_id: str) -> str:
    """Return the shortened url for YouTube video."""
    return f"https://youtu.be/{youtube_id}"


def markdown_list(url: str, title: str) -> str:
    """Return the Markdown list syntax for YouTube video."""
    return f"* [{title}]({url})"


def main(url: str) -> str:
    """Run the program."""
    try:
        youtube_id = video_id(url)
    except Exception as e:
        return e
    title_ = title(url)
    short_url = shorten_url(youtube_id)
    markdown = markdown_list(url=short_url, title=title_)
    return markdown


if __name__ == "__main__":
    used_shell = False
    try:
        url = sys.argv[1]
    except IndexError:
        url = subprocess.run(
            ["pbpaste"], capture_output=True, text=True, check=False
        ).stdout.strip()
        used_shell = True

    output = main(url)

    if used_shell:
        subprocess.run(["pbcopy"], input=str(output).encode("utf-8"), check=False)

    print(output)
