import ctypes as c
from pathlib import Path
import subprocess

import numpy as np

DRAWS = 5_000_000
SEEDS = np.array([*range(1, 101), 1234, 12345, 123456789, *range(2020, 2027)], dtype=np.uint32)
R_STREAM = Path("private/r_stream.bin")
LIB = Path("private/rng.dylib")
PTR = np.ctypeslib.ndpointer(dtype=np.uint32, flags="C_CONTIGUOUS")

def build():
    subprocess.run(["clang++", "-std=c++17", "-O3", "-dynamiclib", "src/rng.cpp", "-o", str(LIB)], check=True)
    if not R_STREAM.exists():
        script = f'set.seed(1); writeBin(runif({DRAWS+7}), "{R_STREAM}", size=4L, endian="little")'
        subprocess.run(["Rscript", "--vanilla", "-e", script], check=True)

def words(values):
    values = np.asarray(values, dtype=np.float64)
    valid = (values > 0) & (values < 1)
    return np.where(valid, values, 0).astype(np.float32).view(np.uint32)

def scan(values, output, draws=DRAWS):
    assert R_STREAM.stat().st_size == 4 * (DRAWS + 7)
    ref = np.memmap(R_STREAM, dtype="<u4", mode="r")
    lib = c.CDLL(str(LIB.resolve()))
    lib.scan.argtypes = [PTR, c.c_size_t, PTR, c.c_size_t, c.c_size_t, PTR, c.c_char_p]
    status = lib.scan(values, len(values), SEEDS, len(SEEDS), draws, ref, str(output).encode())
    if status:
        raise RuntimeError(f"compiled scan failed with code {status}")
    hits = []
    for line in output.read_text().splitlines():
        row, engine, seed, offset = line.split("\t")
        hits.append((int(row), engine, int(seed), int(offset)))
    return hits

def kiss_reference(seed, offset, n):
    mask = (1 << 32) - 1
    x, y, z, w = seed, 521288629, 362436069, 2262615
    discard = 0 if seed == 123456789 else 100
    result = []
    count = 0
    while len(result) < n:
        x = (69069*x + 1234567) % (1 << 32)
        y = (y ^ (y << 13)) & mask
        y = y ^ (y >> 17)
        y = (y ^ (y << 5)) & mask
        z = 65184 * (z % 65536) + z // 65536
        w = 63663 * (w % 65536) + w // 65536
        value = (x + y + z + w*65536) & mask
        if discard:
            discard -= 1
        elif value:
            if count >= offset:
                result.append(value / (1 << 32))
            count += 1
    return np.asarray(result)

def mt_reference(seed, offset, n):
    mask = 2**64 - 1
    state = [seed]
    for i in range(1, 312):
        state.append((6364136223846793005 * (state[-1] ^ (state[-1] >> 62)) + i) & mask)
    result = []
    count = 0
    index = 0
    while len(result) < n:
        joined = (state[index] & 0xffffffff80000000) | (state[(index+1) % 312] & 0x7fffffff)
        value = state[(index+156) % 312] ^ (joined >> 1)
        if joined & 1:
            value ^= 0xb5026f5aa96619e9
        state[index] = value
        index = (index+1) % 312
        value ^= (value >> 29) & 0x5555555555555555
        value ^= (value << 17) & 0x71d67fffeda60000
        value ^= (value << 37) & 0xfff7eee000000000
        value = (value ^ (value >> 43)) >> 11
        if value:
            if count >= offset:
                result.append(value / 2**53)
            count += 1
    return np.asarray(result)

if __name__ == "__main__":
    from frame import save
    build()
    lib = c.CDLL(str(LIB.resolve()))
    lib.prefix.argtypes = [c.c_int, c.c_uint32, np.ctypeslib.ndpointer(dtype=np.float64), c.c_size_t]
    prefixes = [(0, 123456789, [.136984078446403146], 1e-15),
                (1, 123456789, [.348871704556195, .266885709753138, .136646294487686], 1e-14),
                (1, 12345, [.3576297, .4004426, .6893833, .5597356, .5744513, .2076905], 5.1e-8),
                (1, 472195, [.713028143573182, .920524469911484], 1e-14)]
    prefix_pass = []
    for engine, seed, reference, tolerance in prefixes:
        result = np.zeros(len(reference))
        lib.prefix(engine, seed, result, len(result))
        prefix_pass.append(bool(np.allclose(result, reference, rtol=0, atol=tolerance)))

    blocks = []
    expected = set()
    cursor = 0
    for engine, seed, offset, generator in [
        ("kiss32", 123456789, 1_000_113, kiss_reference),
        ("kiss32", 42, 4_999_999, kiss_reference),
        ("mt64", 123456789, 1_000_297, mt_reference),
        ("mt64", 2026, 4_999_999, mt_reference),
    ]:
        block = generator(seed, offset, 8)
        for dtype in (np.float64, np.float32):
            expected.add((cursor, engine, seed, offset))
            blocks.append(np.r_[words(block.astype(dtype)), np.uint32(0)])
            cursor += 9
    config = 'set.seed(1); x=runif(1040031); writeBin(tail(x,8),stdout(),size=8L)'
    # Binary stdout requires a binary connection in R.
    config = config.replace("stdout()", 'file("/dev/stdout","wb",raw=TRUE)')
    block = np.frombuffer(subprocess.check_output(["Rscript", "--vanilla", "-e", config]), dtype="<f8")
    for dtype in (np.float64, np.float32):
        expected.add((cursor, "r_mt", 1, 1_040_023))
        blocks.append(np.r_[words(block.astype(dtype)), np.uint32(0)])
        cursor += 9
    negative_start = cursor
    script = """
    con <- stdout()
    for (tbl in list(faithful, airquality, pressure, trees, mtcars, iris)) {
        for (col in Filter(is.numeric, tbl)) {
            col <- col[is.finite(col)]
            if (length(col) >= 8 && diff(range(col)) > 0) {
                y <- .01 + .98 * (col - min(col)) / diff(range(col))
                cat(paste(sprintf("%.17g", y), collapse=" "), "\\n", file=con)
            }
        }
    }
    """
    real = subprocess.check_output(["Rscript", "--vanilla", "-e", script], text=True)
    measurements = [np.fromstring(line, sep=" ") for line in real.splitlines()]
    for block in measurements:
        blocks.append(np.r_[words(block), np.uint32(0)])
    actual = set(scan(np.concatenate(blocks), Path("private/rng_controls.tsv")))
    false_positive = sum(row >= negative_start for row, *_ in actual)
    check = {"positive_controls": len(expected), "recovered": len(actual & expected),
             "negative_columns": len(measurements), "negative_windows": sum(len(x)-7 for x in measurements),
             "false_positive_windows": false_positive, "other_unexpected_hits": len(actual-expected)-false_positive,
             "stata_published_prefix_checks": prefix_pass, "deepest_zero_based_offset": 4_999_999,
             "pass": actual == expected and all(prefix_pass)}
    save("results/rng_controls.json", check)
    print(check)
    raise SystemExit(0 if check["pass"] else 1)
