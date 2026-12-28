"""Reads the files of the training company. The folder work/ is a copy of start/, so you can break and repair it. All names are made up."""
import csv
import pathlib
import shutil

HERE = pathlib.Path(__file__).parent
WORK = HERE / "work"
TODAY = "2026-12-26"                 # the day of the lesson; the answers are the same whenever you run it


def fresh():
    shutil.rmtree(WORK, ignore_errors=True)
    shutil.copytree(HERE / "start", WORK)


def table(name):
    if not WORK.exists():
        fresh()
    with open(WORK / name, newline="") as file:
        return list(csv.DictReader(file))


def lines(name):
    if not WORK.exists():
        fresh()
    return (WORK / name).read_text().splitlines()
