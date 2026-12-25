"""Certains hébergeurs ont un SQLite trop ancien pour Django (3.31 minimum) : pysqlite3 le remplace."""
import sqlite3
import sys

if sqlite3.sqlite_version_info < (3, 31):
    import pysqlite3  # pip install pysqlite3-binary

    sys.modules["sqlite3"] = pysqlite3
