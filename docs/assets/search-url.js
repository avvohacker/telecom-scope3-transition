(function (root) {
  'use strict';

  function anchorFor(heading) {
    return String(heading)
      .toLowerCase()
      .replace(/[^\p{L}\p{N}\s-]/gu, '')
      .trim()
      .replace(/\s+/g, '-');
  }

  function sourceUrl(chunk, heading, repoBlob) {
    const docPath = chunk._path || chunk.doc_path;
    if (!docPath) {
      return repoBlob;
    }
    const anchor =
      chunk.has_source_heading === false ? '' : anchorFor(heading);
    return (
      repoBlob +
      docPath +
      (anchor ? '#' + encodeURIComponent(anchor) : '')
    );
  }

  const api = { anchorFor, sourceUrl };
  if (typeof module === 'object' && module.exports) {
    module.exports = api;
  } else {
    root.SearchUrl = api;
  }
})(typeof globalThis !== 'undefined' ? globalThis : this);
