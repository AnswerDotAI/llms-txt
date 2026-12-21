import unittest
from llms_txt.discover import find_llms_txt

PAGE = 'https://shop.example/products/blue-mug'
HOSTED = 'https://seogence.com/KnowledgeLayer/shop.example/llms.txt'  # a hosted index on another website

def page(head='', body=''):
    return f'<!doctype html><html><head><title>Blue mug</title>{head}</head><body>{body}</body></html>'

class TestFindLlmsTxt(unittest.TestCase):
    def test_link_element_on_another_origin(self):
        html = page(f'<link rel="describedby" href="{HOSTED}">')
        self.assertEqual(find_llms_txt(PAGE, html), HOSTED)

    def test_relative_href_resolves_against_the_page(self):
        html = page('<link rel="describedby" href="/docs/llms.txt">')
        self.assertEqual(find_llms_txt(PAGE, html), 'https://shop.example/docs/llms.txt')

    def test_relative_href_honours_base_element(self):
        html = page('<base href="https://cdn.shop.example/en/"><link rel="describedby" href="llms.txt">')
        self.assertEqual(find_llms_txt(PAGE, html), 'https://cdn.shop.example/en/llms.txt')

    def test_rel_is_a_token_list_and_case_insensitive(self):
        html = page(f'<LINK REL="author DescribedBy" HREF="{HOSTED}">')
        self.assertEqual(find_llms_txt(PAGE, html), HOSTED)

    def test_link_header(self):
        header = '</products/blue-mug.md>; rel="alternate"; type="text/markdown", </llms.txt>; rel="describedby"'
        self.assertEqual(find_llms_txt(PAGE, '', header), 'https://shop.example/llms.txt')

    def test_unquoted_rel_in_link_header(self):
        self.assertEqual(find_llms_txt(PAGE, '', f'<{HOSTED}>; rel=describedby'), HOSTED)

    def test_header_wins_over_markup(self):
        html = page('<link rel="describedby" href="/other/llms.txt">')
        self.assertEqual(find_llms_txt(PAGE, html, f'<{HOSTED}>; rel="describedby"'), HOSTED)

    def test_alternate_markdown_link_is_not_a_declaration(self):
        html = page(f'<link rel="alternate" type="text/markdown" href="{HOSTED}">')
        self.assertIsNone(find_llms_txt(PAGE, html))

    def test_anchor_in_body_text_does_not_count(self):
        html = page(body=f'<a rel="describedby" href="{HOSTED}">our index</a>')
        self.assertIsNone(find_llms_txt(PAGE, html))

    def test_quoted_or_inert_markup_does_not_count(self):
        tag = f'<link rel="describedby" href="{HOSTED}">'
        for html in (page(f'<!-- {tag} -->'),
                     page(f'<script>document.head.innerHTML += \'{tag}\'</script>'),
                     page(f'<template>{tag}</template>'),
                     page(body=f'<textarea>{tag}</textarea>')):
            with self.subTest(html=html):
                self.assertIsNone(find_llms_txt(PAGE, html))

    def test_non_http_targets_are_ignored(self):
        for href in ('javascript:alert(1)', 'data:text/plain,hi', 'mailto:a@b.example'):
            with self.subTest(href=href):
                self.assertIsNone(find_llms_txt(PAGE, page(f'<link rel="describedby" href="{href}">')))

    def test_no_declaration(self):
        self.assertIsNone(find_llms_txt(PAGE, page()))

unittest.main()
