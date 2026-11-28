import re,itertools

def chunked(it, chunk_sz):
    it = iter(it)
    return iter(lambda: list(itertools.islice(it, chunk_sz)), [])

def parse_llms_txt(txt):
    "Parse llms.txt file contents in `txt` to a `dict`"
    def _p(links):
        link_pat = r'-\s*\[(?P<title>[^\]]+)\]\((?P<url>[^\)]+)\)(?::\s*(?P<desc>.*))?'
        return [m.groupdict() for l in re.split(r'\n+', links.strip()) if (m:=re.search(link_pat, l))]

    start,*rest = re.split(r'^##\s+(.*?$)', txt, flags=re.MULTILINE)
    sects = {k: _p(v) for k,v in dict(chunked(rest, 2)).items()}
    pat = r'^#\s*(?P<title>.+?$)(?:\n+^>\s*(?P<summary>.+?$)$)?(?:\n+^Base URL:\s*(?P<base_url>https?://\S+)[ \t]*$)?(?:\n+(?P<info>.*))?'
    d = re.search(pat, start.strip(), (re.MULTILINE|re.DOTALL)).groupdict()
    if d['base_url']: d['base_url'] = f"{d['base_url'].rstrip('/')}/"
    d['sections'] = sects
    return d

