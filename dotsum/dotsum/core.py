"""dotsum"""

import struct

MAXN = 1024
WIDTH = {1: 1, 2: 2, 3: 4}


def _dec(body):
    return float((lambda v: sum(a * b for a, b in zip(v[:len(v) // 2], v[len(v) // 2:])))(struct.unpack('<%di' % (len(body) // 4), body)))


class DotHalf:
    def __init__(self):
        raise NotImplementedError

    def feed(self, chunk):
        raise NotImplementedError

    def close(self):
        raise NotImplementedError

    def errors(self):
        raise NotImplementedError
