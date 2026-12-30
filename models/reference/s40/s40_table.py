"""Reads the S-40 hull table. Inches at 1/7 model size; heights are measured down from the deck line."""
import csv, pathlib
T = [(r[0], *(float(v) if v else None for v in r[1:])) for r in list(csv.reader(open(pathlib.Path(__file__).with_name("s40_offsets.csv"))))[1:]]
