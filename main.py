import os

LT = [None] * 123
for _c in range(97, 123):
    _ch = chr(_c)
    LT[_c] = [_ch + str(_k) for _k in range(20)]


def encode(s):
    lt = LT
    parts = []
    ap = parts.append
    if len(s) >= 65536:
        sample = s[:2048]
        runs = 1
        prev = sample[0]
        for b in sample[1:]:
            if b != prev:
                runs += 1
                prev = b
        if len(sample) >= runs * 32:
            from itertools import groupby
            for c, g in groupby(s):
                n = len(list(g))
                row = lt[c]
                ap(row[n] if n < 20 else chr(c) + str(n))
            return ''.join(parts)
    prev = s[0]
    count = 1
    for b in s[1:]:
        if b == prev:
            count += 1
        else:
            row = lt[prev]
            ap(row[count] if count < 20 else chr(prev) + str(count))
            prev = b
            count = 1
    row = lt[prev]
    ap(row[count] if count < 20 else chr(prev) + str(count))
    return ''.join(parts)


def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    line = data.split(b'\n', 1)[0]
    if line.endswith(b'\r'):
        line = line[:-1]
    out = encode(line) if line else ''
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + name.rsplit('.', 1)[0] + '.out', 'w') as f:
        f.write(out + '\n')


main()
