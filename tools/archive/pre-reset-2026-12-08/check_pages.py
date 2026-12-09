#!/usr/bin/env python3
"""Check PDF page count using various patterns."""
import urllib.request
import re

def count_pdf_pages(url: str) -> int | None:
    """Try to count pages in a PDF from its URL."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Codebuff/1.0"})
        with urllib.request.urlopen(req, timeout=30) as response:
            data = response.read()
    except Exception as e:
        print(f"  Error downloading {url}: {e}")
        return None

    text = data.decode("latin-1")
    size = len(data)
    print(f"  Downloaded {size} bytes")

    # Pattern 1: /Type /Page count
    pattern1 = re.findall(r"/Type\s+/Page", text)
    print(f"  Pattern /Type /Page: {len(pattern1)} matches")

    # Pattern 2: /Count at document level
    pattern2 = re.findall(r"/Count\s+(\d+)", text)
    print(f"  Pattern /Count: {pattern2[:5]}")

    # Pattern 3: /NumKids
    pattern3 = re.findall(r"/NumKids\s+(\d+)", text)
    print(f"  Pattern /NumKids: {pattern3[:5]}")

    # Pattern 4: Look for the declared page count value
    # Look for 31, 46, etc. near PDF-related keywords
    # Pattern 5: /Kids array length
    pattern5 = re.findall(r"/Kids\s+\[(.*?)\]", text)
    if pattern5:
        kids_text = pattern5[0]
        # Count /Type /Page within Kids
        kids_pages = re.findall(r"/Type\s+/Page", kids_text)
        print(f"  Pattern /Kids /Type /Page: {len(kids_pages)} matches")
    
    # Pattern 6: Just count /Page occurrences
    pattern6 = text.count("/Page")
    print(f"  Pattern /Page total count: {pattern6}")

    # The malmodin file declares 31 pages - check if 31 appears
    if "31" in text:
        idx = text.index("31")
        context = text[max(0, idx - 30):idx + 30]
        print(f"  Found '31' in context: {repr(context)}")

    # Try to find page count near document catalog
    # Look for patterns like "31 objects" or similar
    # Pattern 7: /Size or object counts
    pattern7 = re.findall(r"/Type\s+/Pages", text)
    print(f"  Pattern /Type /Pages: {len(pattern7)}")

    # Return None for now - page counting from PDF is complex
    # The declared value in front matter is the authoritative source
    return None


if __name__ == "__main__":
    # Test with malmodin-lunden-ict-em-2018
    url = "https://mdpi-res.com/d_attachment/sustainability/sustainability-10-03027/article_deploy/sustainability-10-03027-v2.pdf"
    result = count_pdf_pages(url)
    print(f"\nResult: {result}")