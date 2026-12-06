# Source archive

One card per document imported into the corpus, filed under `sources/<publisher>/<id>.md`. A card records metadata, not text: the archive exists so that every claim in the corpus can be traced to a publisher's document, an access date and, where a file was obtained, a checksum.

The register is machine-readable as [`index.json`](index.json), which declares its `version`, its `fields` and one row per source. [`../docs/sources.html`](../docs/sources.html) is the human view, with a filter by domain and year. Both are generated from the cards by `tools/build_sources.py`; `--check` fails when they disagree.

## What a card contains

| Field | Meaning |
|---|---|
| `id` | Stable identifier; also the file name. Prefix it with the publisher (`gsma-`, `sbti-`) so two archives cannot collide. |
| `title` | Title as printed on the document or its official page, not a paraphrase. |
| `publisher` | Organisation that published it. For joint publications, all of them. |
| `domain` | Thematic domain: `net-zero`, `methodology`, `standards`, `energy-efficiency` or `5g`. |
| `year` | Publication year stated by the document or its page. Not the access year. |
| `version` | Edition, revision or effective date, when the document states one. |
| `url` | Official landing page, or the file itself when the publisher offers no page. |
| `file_url` | Direct file link, when there is one. |
| `accessed` | Access date, `YYYY-MM-DD`. |
| `status` | `downloaded` or `metadata-only`; see below. |
| `sha256` | Checksum of the downloaded file; empty when no file was obtained. |
| `bytes`, `pages` | Size and page count of the copy that was read. |
| `licence` | The rights statement the document itself carries, quoted or summarised, and nothing more. |
| `corpus_keys` | Bibliography keys that cite the document, when the corpus already cites it. |

## `metadata-only`

A source is `metadata-only` when the publisher requires an account, a subscription or a form before the file can be read. The card then records only what the public page shows: title, publisher, year, edition, page count, the access rule and the statement that no file was obtained. It carries no hash, because a hash without a file would be a claim about a document nobody here read.

A `metadata-only` card never asserts the contents of the locked document. What it summarises comes from the public abstract, and the card says so. When access is later obtained, the card is completed: status becomes `downloaded`, the hash and byte count are added, and the summary can be rewritten from the text.

## How the hash is computed

```bash
curl -sL -o file.pdf "<file_url>"
sha256sum file.pdf
wc -c file.pdf
```

The SHA-256 (Secure Hash Algorithm, 256-bit) is computed on the bytes as the publisher served them: no text extraction, no re-saving, no conversion. `bytes` is the size of that same file, and `pages` is the page count reported by a PDF reader. The hash identifies the copy that was read; it is not a canonical edition, and a publisher that reissues a file will produce a different one. If a document is downloaded again and the hash changes, the card is updated with the new hash and access date rather than keeping the old one silently.

A hash is never copied from somewhere else, and a hash is never recorded for a file that was not downloaded and checked.

## Rights and quotations

No card reproduces a protected document. The body describes what the document contains, in the words of this archive, and links to the publisher. Where a card quotes, the quotation is one or two sentences with the page or section, attributed to the document, and it is there to show the document's own wording on a point that matters - a licence clause, a version date, an authorship statement. If a licence forbids even that, the card has no quotation.

Third-party documents remain subject to their own rights. The repository's own licence does not extend to them, and a checksum is not a permission to redistribute a file.

## Adding a source

1. Confirm the document exists at a publisher URL, and record what the page says about title, year and edition.
2. Download it if the publisher allows it without an account; compute the hash, the byte count and the page count.
3. Write the card with the fields above, a body of five to ten lines on what the document contains that the corpus needs, and the links.
4. Run `python3 tools/build_sources.py` to rebuild `index.json` and the site table, then `python3 tools/build_sources.py --check` to confirm the three agree.

Adding a source does not change the corpus. A document becomes a citation when the editorial decision is taken, and that decision changes the bibliography and the declared counts, so it is made deliberately and not as a side effect of an import.
