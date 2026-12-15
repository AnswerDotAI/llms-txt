"""Find the llms.txt a page links to with `rel="describedby"`.

A page names the llms.txt that describes it in an HTTP `Link:` header or in a
`<link>` element. That link is the page's own, so it may point to another path
or another website. An agent should read that file as well as the one found by
path. For example, a shop whose llms.txt is hosted on seogence.com:

    >>> find_llms_txt('https://shop.example/products/blue-mug',
    ...     '<link rel="describedby" href="https://seogence.com/KnowledgeLayer/shop.example/llms.txt">')
    'https://seogence.com/KnowledgeLayer/shop.example/llms.txt'
"""
import re
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit

__all__ = ['find_llms_txt']

_LINK_VALUE = re.compile(r'<([^>]*)>((?:\s*;\s*[^;,]*(?:"[^"]*")?)*)')
_REL_PARAM = re.compile(r';\s*rel\s*=\s*(?:"([^"]*)"|([^\s;,]+))', re.I)

def _is_describedby(rel): return 'describedby' in (rel or '').lower().split()

def _http(url): return url if urlsplit(url).scheme in ('http', 'https') else None

def _from_header(link_header, page_url):
    "First `rel=describedby` target in an HTTP `Link:` header value, resolved."
    for m in _LINK_VALUE.finditer(link_header or ''):
        rel = _REL_PARAM.search(m.group(2))
        if rel and _is_describedby(rel.group(1) or rel.group(2)):
            if url := _http(urljoin(page_url, m.group(1).strip())): return url
    return None

class _Links(HTMLParser):
    "Collects <base href> and <link rel=describedby> hrefs; skips inert or text-only content."
    _SKIP = {'template', 'textarea', 'noscript'}
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.base, self.hrefs, self.skip = None, [], 0
    def handle_starttag(self, tag, attrs):
        if tag in self._SKIP: self.skip += 1
        if self.skip: return
        a = dict(attrs)
        if tag == 'base' and self.base is None and a.get('href'): self.base = a['href']
        if tag == 'link' and _is_describedby(a.get('rel')) and a.get('href'): self.hrefs.append(a['href'])
    def handle_endtag(self, tag):
        if tag in self._SKIP and self.skip: self.skip -= 1

def find_llms_txt(page_url, html='', link_header=None):
    "The llms.txt URL `page_url` declares via `Link:` header or `<link rel=describedby>`, else None."
    if url := _from_header(link_header, page_url): return url
    p = _Links()
    p.feed(html or '')
    base = urljoin(page_url, p.base) if p.base else page_url
    for href in p.hrefs:
        if url := _http(urljoin(base, href.strip())): return url
    return None
