from re import findall
from sys import stdin, stdout

stdout.buffer.write(b"".join(c * int(n) for c, n in findall(rb"([a-z])(\d+)", stdin.buffer.read())))
