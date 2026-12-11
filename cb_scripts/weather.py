#!/usr/bin/python

"""Weather from weather.gov."""

import requests
from bs4 import BeautifulSoup as soup

# Go to http://w1.weather.gov/xml/current_obs/ and pick the
# XML weather observations feed.


def main(feed: str = "http://w1.weather.gov/xml/current_obs/") -> str:
    """Weather feed from weather.gov."""
    r = requests.get(feed, timeout=10)
    root = soup(r.text)
    station = root.findAll("station_id")[0].text
    temp = root.findAll("temperature_string")[0].text
    weather = root.findAll("weather")[0].text

    return f"{station} {temp} {weather}"


if __name__ == "__main__":
    print(main())
