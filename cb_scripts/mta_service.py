#!/usr/bin/env python3

"""Python Script to get the status of MTA Service."""

import sys
from urllib.request import urlopen
from xml.etree.ElementTree import parse


def main(line_name: str) -> None:
    """Fetch MTA service status XML and write an HTML report for line_name."""
    with urlopen("http://www.mta.info/status/serviceStatus.txt", timeout=10) as u:
        data = u.read()

    with open("serviceStatus.xml", "wb") as f:
        f.write(data)

    doc = parse("serviceStatus.xml")
    subway = doc.findall("subway")
    lines = subway[0].findall("line")
    try:
        train_line = [
            line for line in lines if line_name in (line.find("name").text or "")
        ][0]
    except IndexError:
        print("No Service Status on mta.info")
        sys.exit(0)

    _train = {
        "name": train_line.find("name").text or "",
        "status": train_line.find("status").text or "",
        "Date": train_line.find("Date").text or "",
        "Time": train_line.find("Time").text or "",
        "text": train_line.find("text").text or "",
    }

    html = """
    <html xmlns="http://www.w3.org/1999/xhtml">
    <body>
            <h1>{name}</h1>
            <h2>Status</h2>
                <p>{status}</p>
            <h2>Date Time</h2>
                <p>{Date} :: {Time}</p>
            <h2>Information</h2>
            <p>
                {text}
            </p>
    </body>
    </html>
    """

    rendered = html.format(**_train)
    print(rendered)

    with open(f"current_{line_name}_train_status.html", "w", encoding="utf-8") as f:
        f.write(rendered)


if __name__ == "__main__":
    main(str(sys.argv[1]))
