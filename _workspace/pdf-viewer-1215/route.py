"""Look inside, then download (her 15 Dec 13:26-13:27; Director's note 13:58).

route(html, slug): every link to one of the site's PDFs (href="pdf/...pdf", the printables pages' own form) opens the
shared viewer printables/view.html?f=<file>&from=<slug> instead of the file. In the same <a> tag only:
  - the bare `download` attribute goes (the viewer's own button downloads);
  - target="_blank" rel="noopener" goes (the viewer has a Back button, so it opens in the same tab);
  - data-pb-item becomes data-pb-view, so lib/pb-measure.js no longer counts the click as a `download`
    (the viewer counts `viewer_open`, and its Download PDF button counts `download` with the same item).
Nothing else in the page changes. Running it again changes nothing (the pattern needs href="pdf/...").
Used by build.py and by _workspace/scales-key-pages-1213/make-key-pages.py (the 28 key pages).
"""
import re

A = re.compile(r'<a\b[^>]*?\bhref="pdf/([^"<>]+?\.pdf)"[^>]*>')


def route(text, slug):
    def fix(m):
        tag, f = m.group(0), m.group(1)
        tag = tag.replace('href="pdf/%s"' % f, 'href="view.html?f=%s&amp;from=%s"' % (f, slug), 1)
        tag = re.sub(r' download(?=[ >])', '', tag)
        tag = tag.replace(' target="_blank" rel="noopener"', '').replace(' target="_blank"', '')
        tag = tag.replace(' data-pb-item=', ' data-pb-view=')
        return tag
    return A.sub(fix, text)
