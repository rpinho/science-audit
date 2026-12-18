"""Read only a verified ENA gzip byte range, yielding complete FASTQ sequences."""
import re
import urllib.parse
import urllib.request
import zlib

SCREEN = 3 * 1024 * 1024
DEEP = 12 * 1024 * 1024
CHUNK = 64 * 1024
MAX_LINE = 1024 * 1024
CONTENT_RANGE = re.compile(r"bytes 0-(\d+)/(\d+)\Z")
INVALID_SEQUENCE = re.compile(rb"[^ACGTRYSWKMBDHVNacgtryswkmbdhvn]")
INVALID_QUALITY = re.compile(rb"[^!-~]")


def gzip_blocks(response, expected, full_file):
    received = 0
    decoder = None
    at_member_end = False
    while received < expected:
        block = response.read(min(CHUNK, expected - received))
        if not block:
            raise ValueError("Response body ended before the announced byte range")
        received += len(block)
        while block:
            if decoder is None:
                decoder = zlib.decompressobj(16 + zlib.MAX_WBITS)
                at_member_end = False
            output = decoder.decompress(block, CHUNK)
            if output:
                yield output
            if decoder.eof:
                block = decoder.unused_data
                decoder = None
                at_member_end = True
            else:
                block = decoder.unconsumed_tail
    if response.read(1):
        raise ValueError("Response body exceeded the announced byte range")
    if full_file and not at_member_end:
        raise ValueError("Full file ended before the final gzip trailer")


def fastq_records(blocks, full_file):
    tail = b""
    record = []
    for block in blocks:
        lines = (tail + block).split(b"\n")
        tail = lines.pop()
        if len(tail) > MAX_LINE:
            raise ValueError("FASTQ line exceeded the supported length")
        for line in lines:
            if len(line) > MAX_LINE:
                raise ValueError("FASTQ line exceeded the supported length")
            record.append(line.rstrip(b"\r"))
            if len(record) == 4:
                header, sequence, separator, qualities = record
                if (not header.startswith(b"@") or len(header) < 2 or header[1:2].isspace()
                        or not separator.startswith(b"+") or not sequence
                        or len(sequence) != len(qualities) or INVALID_SEQUENCE.search(sequence)
                        or INVALID_QUALITY.search(qualities)):
                    raise ValueError("Malformed archive FASTQ record")
                yield sequence
                record.clear()
    if full_file and (tail or record):
        raise ValueError("Full FASTQ file ended inside a record")


def sequences(url, requested, *, timeout=30, opener=urllib.request.urlopen):
    """Exhaust the iterator successfully before treating any counts as valid."""
    parsed = urllib.parse.urlparse(url)
    if (parsed.scheme != "https" or parsed.netloc != "ftp.sra.ebi.ac.uk"
            or not parsed.path.startswith("/vol1/fastq/") or not parsed.path.endswith(".fastq.gz")
            or parsed.query or parsed.fragment):
        raise ValueError("URL is outside the standardized ENA FASTQ endpoint")
    if requested not in {SCREEN, DEEP}:
        raise ValueError("Byte range must be one of the two frozen depths")
    request = urllib.request.Request(
        url, headers={"Range": f"bytes=0-{requested - 1}", "Accept-Encoding": "identity"}
    )
    with opener(request, timeout=timeout) as response:
        if response.geturl() != url:
            raise ValueError("Unexpected read file redirect")
        match = CONTENT_RANGE.fullmatch(response.headers.get("Content-Range", ""))
        encoding = response.headers.get("Content-Encoding", "identity").lower()
        if response.status != 206 or match is None or encoding != "identity":
            raise ValueError("File did not return a validated identity-encoded HTTP 206 response")
        end, total = map(int, match.groups())
        expected = min(requested, total)
        if expected <= 0 or end != expected - 1:
            raise ValueError("Content-Range end does not match the request or the file size")
        length = response.headers.get("Content-Length")
        if length is not None and length != str(expected):
            raise ValueError("Content-Length conflicts with Content-Range")
        full_file = end + 1 == total
        yield from fastq_records(gzip_blocks(response, expected, full_file), full_file)
