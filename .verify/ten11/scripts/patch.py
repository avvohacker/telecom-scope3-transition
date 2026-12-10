import re
p="tools/verify_sources.py"; s=open(p,encoding="utf-8").read()

# 1) module docstring: add chunk contract
s=s.replace('''The automated fetcher cannot repeat the
download, and the register says so.
"""''','''The automated fetcher cannot repeat the
download, and the register says so.

Run contract (2026-12-10): the full register is 138 cards. Measured on
2026-12-10 the whole sequential run took 357 seconds: 94 cards answer
`ok`, 19 are settled offline from recorded browser downloads, 4 are web
pages, 3 declare no public document, and the remaining 18 answer
`unreachable` or `wrong-endpoint` - mostly publisher blocks (403) that no
wait removes. One card alone (freitag-ict-climate-critique-2021) took
60.6 seconds: a landing page that times out twice at 30 seconds and is
then retried as a download. The time goes to (a) the number of cards,
(b) the fixed 1-second pause before each direct download (94 seconds of
the 357), and (c) slow hosts and large files (cellnex-2024: 24.8 seconds
for 44.2 MB). It does not go to one dead card: no card waits forever,
because every request has a timeout.

So the run is split into blocks: `--chunk-size N --chunk-index K` checks
the K-th block of N neighbouring cards in `collect_keys()` order, prints
the elapsed seconds per card and a block summary, and exits 0 only when
every card in the block reached the end. A block that is not run is
reported as not run; nothing is skipped silently. `--timeout` is the one
wait for every HTTP request (default 30 seconds, the value the script
always used); lowering it trades slow-but-real answers for speed and
must be declared in the run log.
"""''')

# 2) constants after DOWNLOAD_HEADERS
s=s.replace('''os.makedirs(CACHE_DIR, exist_ok=True)''','''# One wait for every HTTP request, in seconds (connect and read). It was
# the literal 30 in five places; it is one named value now so a faster run
# is a declared choice, not a hidden edit. Lowering it can turn a slow
# real answer into `unreachable`, so a run that lowers it must say so.
REQUEST_TIMEOUT = 30

# Pause before a direct download, in seconds. It spaces the requests to
# one host; it is not part of any verdict.
DOWNLOAD_PAUSE = 1.0

os.makedirs(CACHE_DIR, exist_ok=True)''')

# 3) timeouts
s=s.replace("timeout=30","timeout=REQUEST_TIMEOUT")
# 4) pause
s=s.replace("time.sleep(1.0)","time.sleep(DOWNLOAD_PAUSE)")
# 5) signatures to thread the timeout through
s=s.replace("def download_to_cache(url, cache_dir):","def download_to_cache(url, cache_dir, timeout=REQUEST_TIMEOUT):")
s=s.replace("with browser_opener().open(req, timeout=REQUEST_TIMEOUT) as response:","with browser_opener().open(req, timeout=timeout) as response:")
s=s.replace("def find_pdf_in_html(html_data, base_url):","def find_pdf_in_html(html_data, base_url, timeout=REQUEST_TIMEOUT):")
s=s.replace("result = download_to_cache(pdf_url, CACHE_DIR)","result = download_to_cache(pdf_url, CACHE_DIR, timeout=timeout)")
s=s.replace("def verify_key(key_name, use_observations=True):","def verify_key(key_name, use_observations=True, timeout=REQUEST_TIMEOUT):")
s=s.replace('with browser_opener().open(req, timeout=REQUEST_TIMEOUT) as resp:\n                page_data = resp.read()','with browser_opener().open(req, timeout=timeout) as resp:\n                page_data = resp.read()')
s=s.replace('with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as resp:\n                landing_data = resp.read()\n                landing_ct = resp.headers.get("Content-Type", "")\n        except Exception:\n            # Some hosts reject the PDF-preferring Accept header; retry plainly.\n            try:\n                req = urllib.request.Request(file_url, headers={"User-Agent": USER_AGENT})\n                with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as resp:',
            'with urllib.request.urlopen(req, timeout=timeout) as resp:\n                landing_data = resp.read()\n                landing_ct = resp.headers.get("Content-Type", "")\n        except Exception:\n            # Some hosts reject the PDF-preferring Accept header; retry plainly.\n            try:\n                req = urllib.request.Request(file_url, headers={"User-Agent": USER_AGENT})\n                with urllib.request.urlopen(req, timeout=timeout) as resp:')
s=s.replace("found = find_pdf_in_html(landing_data, file_url)","found = find_pdf_in_html(landing_data, file_url, timeout=timeout)")
s=s.replace("result = download_to_cache(file_url, CACHE_DIR)","result = download_to_cache(file_url, CACHE_DIR, timeout=timeout)")

# 6) collect_keys: add chunk slicing
s=s.replace('''def collect_keys(only_keys=None, limit=None):''','''def chunk_keys(keys, chunk_size, chunk_index):
    """Return the chunk_index-th block (0-based) of chunk_size neighbouring keys."""
    if chunk_size is None:
        return list(keys)
    start = chunk_index * chunk_size
    return list(keys[start:start + chunk_size])


def collect_keys(only_keys=None, limit=None):''')

# 7) main: arguments, chunk selection, per-card timing, block summary, state merge not needed (documented)
s=s.replace('''    parser.add_argument("--limit", type=int, default=None)''','''    parser.add_argument("--timeout", type=float, default=REQUEST_TIMEOUT,
                        help="seconds to wait for one HTTP request (default 30)")
    parser.add_argument("--chunk-size", type=int, default=None,
                        help="check this many neighbouring cards per block")
    parser.add_argument("--chunk-index", type=int, default=0,
                        help="which block to check, 0-based")
    parser.add_argument("--limit", type=int, default=None)''')

s=s.replace('''    keys_to_check = collect_keys(only_keys=args.only if args.only else None,
                                  limit=args.limit)

    print(f"Verifying {len(keys_to_check)} source cards...")
    print("=" * 80)

    results = []
    for i, key in enumerate(keys_to_check, 1):
        print(f"\\n[{i}/{len(keys_to_check)}] {key}")
        result = verify_key(key, use_observations=not args.ignore_observations)
        results.append(result)
        v = result["verdict"]
        print(f"  verdict: {v}", end="")
        if result.get("pages_missing"):
            print("  pages-missing: Yes", end="")
        print()''','''    all_keys = collect_keys(only_keys=args.only if args.only else None,
                            limit=args.limit)
    keys_to_check = chunk_keys(all_keys, args.chunk_size, args.chunk_index)
    if not keys_to_check:
        print(f"Chunk {args.chunk_index} is empty: {len(all_keys)} cards, "
              f"chunk size {args.chunk_size}. Nothing was verified.")
        return

    block_of = ""
    if args.chunk_size:
        blocks = -(-len(all_keys) // args.chunk_size)
        block_of = f" (chunk {args.chunk_index + 1} of {blocks})"
    print(f"Verifying {len(keys_to_check)} source cards{block_of} "
          f"of {len(all_keys)}; timeout {args.timeout:g}s per request...")
    print("=" * 80)

    results = []
    run_started = time.time()
    for i, key in enumerate(keys_to_check, 1):
        print(f"\\n[{i}/{len(keys_to_check)}] {key}")
        started = time.time()
        result = verify_key(key, use_observations=not args.ignore_observations,
                            timeout=args.timeout)
        result["seconds"] = round(time.time() - started, 2)
        results.append(result)
        v = result["verdict"]
        print(f"  verdict: {v} ({result['seconds']:.1f}s)", end="")
        if result.get("pages_missing"):
            print("  pages-missing: Yes", end="")
        print()
    elapsed = time.time() - run_started''')

s=s.replace('''    # Write state file if requested
    if args.output_state:''','''    # Block result: every card in this block reached a verdict. A card that
    # answers `unreachable` is a completed check with a red verdict, not a
    # missing one; the exit code stays 0 so the block can be read as done.
    print(f"\\nBlock{block_of}: {len(results)} of {len(keys_to_check)} cards reached a "
          f"verdict in {elapsed:.1f}s; {len(all_keys) - len(keys_to_check)} cards are in "
          f"other blocks and were not checked by this run.")

    # Write state file if requested. With --chunk-* the file holds this block
    # only; merging blocks is the caller's job, and the file must not be read
    # as the full register state.
    if args.output_state:''')

open(p,"w",encoding="utf-8").write(s)
print("patched")
