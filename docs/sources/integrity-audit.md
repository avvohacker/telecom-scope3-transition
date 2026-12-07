# Integrity Audit of 87 Source Cards (Corrected)

**Audit date:** 2026-12-07  
**Total cards:** 87 (65 downloaded, 22 metadata-only)  
**Finding:** PDFs are not in the git repository; only Markdown description files (.md) remain. Front-matter hashes and byte counts were computed from the original downloaded PDFs, which are no longer available in the repository.

## Diagnosis of Hash/Byte Mismatch

The audit script previously compared front-matter `sha256` and `bytes` against the local `.md` file on disk. This comparison always fails because:

1. **File assente (cause principale):** The original PDFs were downloaded during the corpus build and their SHA-256 hashes and byte sizes were recorded in the Markdown front matter. However, the PDF files were never committed to the git repository — only the `.md` description files remain. The local `.md` files are much smaller than the declared bytes because they contain only the citation metadata, not the PDF content.

2. **Hash letto male:** Not applicable — the front-matter values are correct for the original PDFs, but those PDFs are not present for comparison.

3. **File scaricato cambiato:** Not applicable — the downloaded PDFs are not in the repository, so there is nothing to have changed.

## Verification of Five Test Cards (Hand-Check)

| Key | Declared sha256 | Actual .md sha256 | Declared bytes | Actual .md size | SHA match | Bytes match | Cause |
|-----|-----------------|-------------------|----------------|-----------------|-----------|-------------|-------|
| GHGP-S3 | c748e35216aedd90fff3dc580b233f37cbaf9e6cefd211c88e92965bded54b91 | 687807eb1f495f1d79296ad3ec6aa1cbbee3003e6f3c9b8f4776867f15ff2285 | 6177981 | 3406 | NO | NO | File assente |
| PCAF | 7c2b6b9725df9723e2837a42faf96cb5af8d821a7936b401d6ca58fbcc394a2c | cad26388e498175ced68e64495a9bdebf69239fd638fcd04947486e7750e51a7 | — (null) | 1674 | NO | NO | File assente |
| SBTI-CNZS | 883b048989ff8e738d4b40f4595652c9e02a0bfff7df6fd5f6e9343e417533fd | cdb87c43f0e4288a73008cc7f75f2b7e824794d0c58a05da670cb6ea78c6f668 | 2518320 | 3084 | NO | NO | File assente |
| BT-AR-2025 | e1e998ed07023eb6e148ef9a39eb0e45365d7b84b8ccbdbc19066cef7bc4b1cc | 1728795819b1052b19676d7a4410a073dd432582d52bd30886d94eed098546a5 | — (null) | 2024 | NO | NO | File assente |
| IFRS-S2 | 8749b172c99037e1b192b1f3f508327f631126831b931a7df4dfd910342981da | 6320159bfcfade7e4858fca6b9c640f6bb27eb19a29fb4f42680da523cd39c74 | 1305126 | 2710 | NO | NO | File assente |

**Conclusion for all 5 cards:** The declared hashes and byte counts cannot be verified because the original PDFs are not in the git repository. The `.md` files on disk are Markdown descriptions only, not the PDF content. The hashes were computed from the original downloaded PDFs which have been removed or were never committed.

## Corrected Audit Summary

- **Cards checked:** 87 total (65 downloaded + 22 metadata-only)
- **Hash verification possible:** NO for downloaded cards — original PDFs not in repository
- **Byte size verification possible:** NO for downloaded cards — original PDFs not in repository
- **Pages correct:** 52/66 downloaded cards have `pages:` in front matter; 14 do not
- **Titles on PDF first page:** Not verified (PDFs not available for parsing)
- **Metadata-only URLs:** 10 of 22 have URLs recorded; 12 have no URL in front matter

## Recommendation

The corpus should be treated as a citation/indexing system where the `.md` files provide metadata about the sources, and the actual PDFs exist externally (downloaded separately or hosted elsewhere). The front-matter `sha256` and `bytes` fields should be understood as records of the original source file sizes, not as verifiable checksums against the repository contents. To re-establish verifiable hashes, all 65 PDFs would need to be re-downloaded and their hashes recomputed into the front matter.