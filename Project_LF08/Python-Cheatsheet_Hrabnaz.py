# -*- coding: utf-8 -*-
"""
Python-Cheatsheet
Autor: Hrabnaz
Stand: 2025-11-05
Lizenz: CC BY 4.0

Hinweis: Dieses Cheatsheet ist als schnelle Referenz gedacht. Es deckt gängige Aufgaben, Syntax und Best Practices in Python 3.11+ ab.
"""

# =============================================================
# 0) Schnellstart
# =============================================================
# Installation / Umgebung
#   py -m venv .venv             # Windows
#   source .venv/bin/activate    # macOS/Linux
#   pip install -U pip
#   pip install <paket>
#   python --version

# Ausführen
#   python script.py
# REPL / interaktiv
#   python -i

# Shebang (Unix):
#   #!/usr/bin/env python3

# -------------------------------------------------------------
# 1) Grundsyntax & Datentypen
# -------------------------------------------------------------

# Zahlen
x = 42                 # int
pi = 3.14159           # float
z = 3 + 4j             # complex

# Bool & None
flag = True            # oder False
nichts = None

# Strings (immutable)
name = "Ada"
mehrzeilig = """Zeile 1
Zeile 2"""
# F-Strings
msg = f"Hallo {name}, pi≈{pi:.2f}"
# Raw-Strings (z.B. für Regex oder Windows-Pfade)
raw = r"C:\Users\Name"

# Listen (mutable)
nums = [1, 2, 3]
nums.append(4)
nums2 = nums + [5, 6]
# Slicing
teil = nums2[1:4]

# Tupel (immutable)
tup = ("x", 1)
# Unpacking
xname, xnum = tup

# Sets (ungeordnet, unikate)
unique = {1, 2, 2, 3}
unique.add(4)

# Dictionaries (Mapping)
user = {"id": 1, "name": "Ada"}
user["active"] = True

# Typumwandlungen
s = str(123)  # '123'
i = int("123")  # 123
f = float("1.5")  # 1.5

# -------------------------------------------------------------
# 2) Kontrollstrukturen
# -------------------------------------------------------------

# if / elif / else
if x > 0:
    status = "positiv"
elif x == 0:
    status = "null"
else:
    status = "negativ"

# for-Schleife
for i in range(3):
    pass

# while-Schleife
c = 0
while c < 3:
    c += 1

# match/case (Python 3.10+)
match status:
    case "positiv":
        note = ">0"
    case "null":
        note = "=0"
    case _:
        note = "<0"

# Kurzformen
res = "ok" if flag else "fail"

# -------------------------------------------------------------
# 3) Funktionen & Scopes
# -------------------------------------------------------------

def add(a: int, b: int) -> int:
    """Addiert zwei Zahlen."""
    return a + b

# Default-Argumente & kwargs

def greet(name: str, *, excited: bool = True) -> str:
    base = f"Hallo {name}"
    return base + ("!" if excited else ".")

# *args / **kwargs

def debug(*args, **kwargs):
    print("ARGS:", args)
    print("KWARGS:", kwargs)

# Lambda
square = lambda n: n * n  # noqa: E731

# Closures

def make_adder(x):
    def inner(y):
        return x + y
    return inner

# -------------------------------------------------------------
# 4) Comprehensions, Generatoren, Iteratoren
# -------------------------------------------------------------

# List/Dict/Set Comprehensions
squares = [n * n for n in range(10) if n % 2 == 0]
index_map = {c: i for i, c in enumerate("abc")}
unique_len = {len(w) for w in ["aa", "bbb", "aa"]}

# Generator

def gen_even(limit):
    for n in range(limit + 1):
        if n % 2 == 0:
            yield n

# Iterator-Protokoll
class Count:
    def __init__(self, start=0, stop=3):
        self.n = start
        self.stop = stop
    def __iter__(self):
        return self
    def __next__(self):
        if self.n >= self.stop:
            raise StopIteration
        val = self.n
        self.n += 1
        return val

# -------------------------------------------------------------
# 5) Fehler & Ausnahmen
# -------------------------------------------------------------

try:
    r = 10 / 0
except ZeroDivisionError as e:
    r = None
else:
    pass
finally:
    pass

# Eigene Ausnahme
class MyError(Exception):
    pass

# raise MyError("etwas ging schief")

# -------------------------------------------------------------
# 6) Dateien & Pfade
# -------------------------------------------------------------

from pathlib import Path
p = Path("./beispiel.txt")
p.write_text("Hallo Welt
", encoding="utf-8")
content = p.read_text(encoding="utf-8")

# Kontextmanager
with open(p, "a", encoding="utf-8") as f:
    f.write("Mehr Text
")

# -------------------------------------------------------------
# 7) Module, Pakete & Imports
# -------------------------------------------------------------

# Dateistruktur:
#   paket/
#     __init__.py
#     mod.py
#     utils/
#       __init__.py
#       helper.py

# Importvarianten
# from math import sqrt as wSqrt
# import os
# import sys

# __name__ Guard
if __name__ == "__main__":
    # Nur beim Direktaufruf
    pass

# -------------------------------------------------------------
# 8) Objektorientierung (OOP)
# -------------------------------------------------------------

class Person:
    def __init__(self, name: str):
        self.name = name
    def hello(self) -> str:
        return f"Ich bin {self.name}"

class Student(Person):
    def __init__(self, name: str, matrikel: int):
        super().__init__(name)
        self.matrikel = matrikel
    def hello(self) -> str:  # Überschreiben
        return f"Student {self.name} ({self.matrikel})"

# Dataclass (komfortabel für Datenobjekte)
from dataclasses import dataclass
@dataclass
class Point:
    x: float
    y: float

# -------------------------------------------------------------
# 9) Typisierung (typing)
# -------------------------------------------------------------
from typing import Optional, Iterable, Iterator, Callable, Any, Union

Number = Union[int, float]

def safe_div(a: Number, b: Number) -> Optional[float]:
    return a / b if b else None

# -------------------------------------------------------------
# 10) Standardbibliothek (Auswahl)
# -------------------------------------------------------------

# os / sys / env
import os, sys
cwd = os.getcwd()
pyver = sys.version

# pathlib (siehe oben)
# datetime
from datetime import date, datetime, timedelta, timezone
now = datetime.now(timezone.utc)
next_week = now + timedelta(days=7)

# math / statistics / random
import math, statistics, random
root2 = math.sqrt(2)
median = statistics.median([1, 2, 3])
rand = random.random()

# itertools / functools / collections
import itertools, functools
from collections import Counter, defaultdict, deque, namedtuple
pairs = list(itertools.combinations([1,2,3], 2))
cache = functools.lru_cache(maxsize=128)
NT = namedtuple("NT", "a b")

# re (Regex)
import re
m = re.search(r"(\d+)", "abc123")
num = int(m.group(1)) if m else None

# json / csv
import json, csv
js = json.dumps({"a": 1}, ensure_ascii=False)
obj = json.loads(js)

# sqlite3 (eingebaute DB)
import sqlite3
with sqlite3.connect(":memory:") as conn:
    cur = conn.cursor()
    cur.execute("create table t(x int)")
    cur.execute("insert into t values (42)")
    cur.execute("select * from t")
    rows = cur.fetchall()

# urllib (HTTP, ohne Drittanbieter)
from urllib.request import urlopen
# with urlopen("https://example.com") as resp:
#     html = resp.read().decode("utf-8")

# logging
import logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
log = logging.getLogger("app")
log.info("Start")

# argparse (CLI)
import argparse

def cli():
    parser = argparse.ArgumentParser(description="Demo CLI")
    parser.add_argument("name")
    parser.add_argument("--times", type=int, default=1)
    args = parser.parse_args([])  # Beispiel: leer für Demos
    for _ in range(args.times):
        print(f"Hallo {args.name}")

# unittest (eingebautes Test-Framework)
import unittest

class TestMath(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

# -------------------------------------------------------------
# 11) Kontextmanager & Decorators
# -------------------------------------------------------------

from contextlib import contextmanager

@contextmanager
def timing(label: str):
    import time
    t0 = time.perf_counter()
    try:
        yield
    finally:
        dt = time.perf_counter() - t0
        print(f"{label}: {dt:.3f}s")

# Decorator-Beispiel

def traced(func: Callable) -> Callable:
    def wrapper(*a, **kw):
        print(f"→ {func.__name__}({a}, {kw})")
        out = func(*a, **kw)
        print(f"← {out}")
        return out
    return wrapper

@traced
def mul(a, b):
    return a * b

# -------------------------------------------------------------
# 12) Parallelität & Nebenläufigkeit
# -------------------------------------------------------------

# Threads (I/O-bound)
import threading

def worker(n):
    print(f"worker {n}")

threads = [threading.Thread(target=worker, args=(i,)) for i in range(2)]
[t.start() for t in threads]
[t.join() for t in threads]

# multiprocessing (CPU-bound)
import multiprocessing as mp

def square_fn(x):
    return x * x

with mp.Pool(processes=2) as pool:
    squares_mp = pool.map(square_fn, [1, 2, 3, 4])

# asyncio (hohe Anzahl an I/O)
import asyncio

async def async_job(i):
    await asyncio.sleep(0.01)
    return i

async def run_async_demo():
    res = await asyncio.gather(*(async_job(i) for i in range(3)))
    return res

# asyncio.run(run_async_demo())

# -------------------------------------------------------------
# 13) Best Practices & Idiome
# -------------------------------------------------------------

# • PEP 8 (Stil), PEP 20 (Zen of Python -> import this)
# • f-Strings, type hints, pathlib, context manager, logging
# • Exceptions statt Error-Codes; EAFP statt LBYL
# • Keine veränderlichen Default-Argumente (z.B. list) verwenden

def append_safe(x, lst=None):
    if lst is None:
        lst = []
    lst.append(x)
    return lst

# • List Comprehensions & Generatoren bevorzugen
# • Dateien und Ressourcen stets mit 'with' öffnen
# • Virtual Envs pro Projekt

# -------------------------------------------------------------
# 14) Packaging & Distribution (Kurz)
# -------------------------------------------------------------

# pyproject.toml (PEP 621) – modernes Packaging
#   [project]
#   name = "meinpaket"
#   version = "0.1.0"
#   dependencies = ["requests"]
#   [build-system]
#   requires = ["setuptools", "wheel"]
#   build-backend = "setuptools.build_meta"

# Build & Install
#   pip install -U build twine
#   python -m build
#   twine upload dist/*

# -------------------------------------------------------------
# 15) Nützliche Snippets
# -------------------------------------------------------------

# Timer / Benchmark
import time

def bench(fn, *a, repeats=3, **kw):
    t = []
    for _ in range(repeats):
        t0 = time.perf_counter()
        fn(*a, **kw)
        t.append(time.perf_counter() - t0)
    return min(t), sum(t)/len(t), max(t)

# Chunking

def chunks(seq, size):
    for i in range(0, len(seq), size):
        yield seq[i:i+size]

# Flatten
from itertools import chain
flattened = list(chain.from_iterable([[1,2],[3,4]]))

# Datei-Hash (SHA-256)
import hashlib

def sha256_of(path: str) -> str:
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(8192), b''):
            h.update(block)
    return h.hexdigest()

# -------------------------------------------------------------
# 16) Debugging
# -------------------------------------------------------------

# Built-in Debugger (Python 3.7+): breakpoint()
#   breakpoint()  # startet pdb (oder konfigurierten Debugger)

# pprint
from pprint import pprint
pprint({"a": [1,2,3], "b": {"x": 1}})

# -------------------------------------------------------------
# 17) Moderne Sprachfeatures (3.8+)
# -------------------------------------------------------------

# Walrus-Operator (:=)
if (n := len(nums2)) > 3:
    pass

# Position-only / Keyword-only Params

def f(pos_only, /, standard, *, kw_only):
    return pos_only, standard, kw_only

# Pattern Matching (siehe oben)

# -------------------------------------------------------------
# Ende des Cheatsheets
# -------------------------------------------------------------

