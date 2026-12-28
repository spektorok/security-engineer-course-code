"""Three versions of one rule. The journal has the same lines as in the last lesson."""
import collections
import datetime
import json
import pathlib

HERE = pathlib.Path(__file__).parent


def read(name="week.log"):
    return [json.loads(line) for line in (HERE / name).read_text().splitlines()]


def windows(events, minutes):
    """puts the lines into boxes: one address, one piece of time"""
    boxes = collections.defaultdict(list)
    for event in events:
        moment = datetime.datetime.fromisoformat(event["time"])
        start = moment.timestamp() // (minutes * 60) * (minutes * 60)
        boxes[start, event["from"]].append(event)
    return sorted(boxes.items())


def names(box, result):
    return {event["who"] for event in box if event["result"] == result}


def wrong(box):
    return sum(event["result"] == "wrong password" for event in box)


def version1(events):
    """10 wrong passwords from one address in 10 minutes"""
    return [(start, ip, box) for (start, ip), box in windows(events, 10) if wrong(box) >= 10]


def version2(events):
    """100 wrong passwords from one address in a minute"""
    return [(start, ip, box) for (start, ip), box in windows(events, 1) if wrong(box) >= 100]


def version3(events, limit=10):
    """version 2, and also: 10 names from one address in an hour that made a mistake and never got in"""
    quiet = []
    for (start, ip), box in windows(events, 60):
        lost = names(box, "wrong password") - names(box, "ok")
        if len(lost) >= limit:
            quiet.append((start, ip, box))
    return version2(events) + quiet
