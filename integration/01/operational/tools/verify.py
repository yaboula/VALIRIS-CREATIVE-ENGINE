#!/usr/bin/env python3
"""Verify an integrated VALIRIS distribution without Git or third-party modules.

This is a structural and byte-integrity check, not an independent intellectual
audit, a native-host activation test, or a claim about application quality.
The immutable package identities below were read from the approved Git tree,
independently of the distribution builder. Report files must be outside ROOT.
"""
from __future__ import annotations

import argparse
import hashlib
import html
from html.parser import HTMLParser
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import sys
from urllib.parse import unquote, urlsplit

sys.dont_write_bytecode = True

CREATIVE_COMMIT = '051a01726708b41572b0d70864e7a079ac48a73c'
REALIZATION_COMMIT = '558b1c7ec45a7c4ed9dc1b2c8a5f61851ed58e38'
ENTRY_FILES = ('AGENTS.md', 'START.md', 'ORIENTATION.md', 'USAGE.md',
               'LIMITATIONS.md', 'EXTERNAL-INTEGRATION.md', 'catalog.json')
# Replaced once at authoring from git ls-tree at the pinned approved revision.
# No builder, repository, network or current working directory is consulted at run time.
CANONICAL_FILES = {'collection/skills/valiris-arquitectura-experiencia/SKILL.md': {'blob': 'fd3a8e41245aa230067f60054932fb4e74cba361',
                                                                 'mode': '100644'},
 'collection/skills/valiris-arquitectura-experiencia/agents/openai.yaml': {'blob': 'f9059c553bf15065e62e0eb624c99234fd5282b4',
                                                                           'mode': '100644'},
 'collection/skills/valiris-arquitectura-experiencia/references/constitution.md': {'blob': 'c48ebf77e01d0629a7525a832c3a41da3ede087b',
                                                                                   'mode': '100644'},
 'collection/skills/valiris-arquitectura-experiencia/references/questions.md': {'blob': '88eb4fbca5d4ad4452521fea580a5118c9134621',
                                                                                'mode': '100644'},
 'collection/skills/valiris-concepto-creativo/SKILL.md': {'blob': '1036772d69aa398a4bef362fbb377af0485006c4',
                                                          'mode': '100644'},
 'collection/skills/valiris-concepto-creativo/agents/openai.yaml': {'blob': '28af0ef1a42f0eb2c4aac82ed8f5a2ac6e2f4b89',
                                                                    'mode': '100644'},
 'collection/skills/valiris-concepto-creativo/references/constitution.md': {'blob': '2df1fa501137c76cbacd3622d3b2d7c7cebed5c2',
                                                                            'mode': '100644'},
 'collection/skills/valiris-concepto-creativo/references/questions.md': {'blob': '5774c0501194a8dfefa384a05b854787839cc114',
                                                                         'mode': '100644'},
 'collection/skills/valiris-conceptos-interaccion/SKILL.md': {'blob': 'bf6b8328372b5a5f62bd3bc503481422bd2ea4eb',
                                                              'mode': '100644'},
 'collection/skills/valiris-conceptos-interaccion/agents/openai.yaml': {'blob': 'c38be001f24e1e003d2e85951e9d9767d981b63f',
                                                                        'mode': '100644'},
 'collection/skills/valiris-conceptos-interaccion/references/constitution.md': {'blob': '58693eca9ff4bd6577420f6ac9dddf0035ba17af',
                                                                                'mode': '100644'},
 'collection/skills/valiris-conceptos-interaccion/references/questions.md': {'blob': '289942620f3533f2965e04f6cf1548077dc338c6',
                                                                             'mode': '100644'},
 'collection/skills/valiris-conceptos-interfaz/SKILL.md': {'blob': 'b0cfc9f55ba69dbf348687cd86dad38fa7f9868f',
                                                           'mode': '100644'},
 'collection/skills/valiris-conceptos-interfaz/agents/openai.yaml': {'blob': 'e115d7e11054c962ec4fc82cfdf567b3489ec7a7',
                                                                     'mode': '100644'},
 'collection/skills/valiris-conceptos-interfaz/references/constitution.md': {'blob': '9f3d9f34be734d2fba63e09a3f72a03a3d9bfdbb',
                                                                             'mode': '100644'},
 'collection/skills/valiris-conceptos-interfaz/references/questions.md': {'blob': '01fed72fc30f5fe9d8833d5420bfc35f56bd5266',
                                                                          'mode': '100644'},
 'collection/skills/valiris-direccion-artistica/SKILL.md': {'blob': '178f2ba2cd41a6428cbc4ae260370c34bc33be42',
                                                            'mode': '100644'},
 'collection/skills/valiris-direccion-artistica/agents/openai.yaml': {'blob': '1f83653f8d1874ee0d59a3880ac905cb8258b289',
                                                                      'mode': '100644'},
 'collection/skills/valiris-direccion-artistica/references/constitution.md': {'blob': 'c57ab0e4228515d4441cfe58acca0d64af918ea9',
                                                                              'mode': '100644'},
 'collection/skills/valiris-direccion-artistica/references/questions.md': {'blob': 'b1825a805b60b52724b5e020d0750dbb7d3d2200',
                                                                           'mode': '100644'},
 'collection/skills/valiris-experiencia-usuario/SKILL.md': {'blob': '5927a8acb3b5255162fe0b7739491c80685e1669',
                                                            'mode': '100644'},
 'collection/skills/valiris-experiencia-usuario/agents/openai.yaml': {'blob': 'affc2437a01160934e58740e8e2152b8b8966277',
                                                                      'mode': '100644'},
 'collection/skills/valiris-experiencia-usuario/references/constitution.md': {'blob': 'cc8cee7fc2a372e86f200bbeb9b5004555f27ccb',
                                                                              'mode': '100644'},
 'collection/skills/valiris-experiencia-usuario/references/questions.md': {'blob': '4969cf190e07c824f0ab8d9f553cb219ab933dc0',
                                                                           'mode': '100644'},
 'collection/skills/valiris-soluciones-funcionales/SKILL.md': {'blob': '22c233e657de46e9b341eec413918d3aa024faf8',
                                                               'mode': '100644'},
 'collection/skills/valiris-soluciones-funcionales/agents/openai.yaml': {'blob': '21f89201c1a080bbedc9a144d6747c36ad1d4dfe',
                                                                         'mode': '100644'},
 'collection/skills/valiris-soluciones-funcionales/references/constitution.md': {'blob': '188f4923a50a224f90d5a3f26147a0104156d3ac',
                                                                                 'mode': '100644'},
 'collection/skills/valiris-soluciones-funcionales/references/questions.md': {'blob': '7b0465dffc6fb168c4db7ef4f5d525ca4ac9fdaf',
                                                                              'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-diagnostico-perfeccionamiento/SKILL.md': {'blob': 'f00998ad0553ed0cfd2f50492cc8359d7338bd68',
                                                                                         'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-diagnostico-perfeccionamiento/agents/openai.yaml': {'blob': 'e5d09c6211aa94f516e59edb9300d84b1ab3389e',
                                                                                                   'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-diagnostico-perfeccionamiento/references/causal-investigation.md': {'blob': '6e91c288372b0ca3101d4b23438dc5f9dcb9fd58',
                                                                                                                   'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-diagnostico-perfeccionamiento/references/material-judgment.md': {'blob': 'bf9efd7b2f116369df1c4aa87c9b56f3c3b6f0a6',
                                                                                                                'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-ingenieria-realizacion/SKILL.md': {'blob': '69671b51a01e6d63d85df22e9957c62b373378f3',
                                                                                  'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-ingenieria-realizacion/agents/openai.yaml': {'blob': '95141a27a6063198e17fb04b0d9366c20aceb24a',
                                                                                            'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-ingenieria-realizacion/references/computational-representations.md': {'blob': 'b6f05fee89d5e73b8d2e718397e1187d469cb111',
                                                                                                                     'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-ingenieria-realizacion/references/rendering-and-performance.md': {'blob': '296b0202c51444ca1960be8596f61dfcddd85916',
                                                                                                                 'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-ingenieria-realizacion/references/state-and-recovery.md': {'blob': '7f0f63d4268224800d1e51b6128f65e3468afdb3',
                                                                                                          'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-interaccion-acceso/SKILL.md': {'blob': 'c4d77673a414047e8845a80d04bdb1f3bbde8bc2',
                                                                              'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-interaccion-acceso/agents/openai.yaml': {'blob': 'c2ed64771a3321d4fa9b526bd15f2fff9ad9ee97',
                                                                                        'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-interaccion-acceso/references/access-and-input.md': {'blob': '855c8f2225741ec2bd4247bf0f0886e308e45e54',
                                                                                                    'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-interaccion-acceso/references/operations-and-continuity.md': {'blob': 'd7c3edb26264bfb1c5620c592f564990ea0f2c63',
                                                                                                             'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-movimiento-medios/SKILL.md': {'blob': '848622f9d49c911b8181aafc1827a5656fae6f19',
                                                                             'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-movimiento-medios/agents/openai.yaml': {'blob': 'a2b53cbd422e29e7685b18de4400b09d61d16a04',
                                                                                       'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-movimiento-medios/references/composition-and-media.md': {'blob': '62c83c40f9f0c9fe7182a6bab7574bbf9eed105c',
                                                                                                        'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-movimiento-medios/references/temporal-mechanics.md': {'blob': '69975233fae4302709e20e398d12810a1f3eba3f',
                                                                                                     'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-realizacion-visual/SKILL.md': {'blob': '37a08bb49232272eb29de9923560830a050df7d2',
                                                                              'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-realizacion-visual/agents/openai.yaml': {'blob': 'f43e311cfb768e83920186b2c1de37a3bfa7320e',
                                                                                        'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-realizacion-visual/references/color-image-and-matter.md': {'blob': '33343816dd634da1c096c84dc667b2b06853e5be',
                                                                                                          'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-realizacion-visual/references/composition-and-type.md': {'blob': 'ba6cf3fc9e439b30906a6ce13c3efac464a0d385',
                                                                                                        'mode': '100644'},
 'realization-engine/mission-02/skills/valiris-realizacion-visual/references/responsive-craft.md': {'blob': '2fed54d10c8d24c4171c45470a31ac00c3a7e25f',
                                                                                                    'mode': '100644'}}
EXPECTED_SKILLS = {'valiris-arquitectura-experiencia': {'engine': 'creative',
                                      'path': 'collection/skills/valiris-arquitectura-experiencia/SKILL.md'},
 'valiris-concepto-creativo': {'engine': 'creative',
                               'path': 'collection/skills/valiris-concepto-creativo/SKILL.md'},
 'valiris-conceptos-interaccion': {'engine': 'creative',
                                   'path': 'collection/skills/valiris-conceptos-interaccion/SKILL.md'},
 'valiris-conceptos-interfaz': {'engine': 'creative',
                                'path': 'collection/skills/valiris-conceptos-interfaz/SKILL.md'},
 'valiris-diagnostico-perfeccionamiento': {'engine': 'realization',
                                           'path': 'realization-engine/mission-02/skills/valiris-diagnostico-perfeccionamiento/SKILL.md'},
 'valiris-direccion-artistica': {'engine': 'creative',
                                 'path': 'collection/skills/valiris-direccion-artistica/SKILL.md'},
 'valiris-experiencia-usuario': {'engine': 'creative',
                                 'path': 'collection/skills/valiris-experiencia-usuario/SKILL.md'},
 'valiris-ingenieria-realizacion': {'engine': 'realization',
                                    'path': 'realization-engine/mission-02/skills/valiris-ingenieria-realizacion/SKILL.md'},
 'valiris-interaccion-acceso': {'engine': 'realization',
                                'path': 'realization-engine/mission-02/skills/valiris-interaccion-acceso/SKILL.md'},
 'valiris-movimiento-medios': {'engine': 'realization',
                               'path': 'realization-engine/mission-02/skills/valiris-movimiento-medios/SKILL.md'},
 'valiris-realizacion-visual': {'engine': 'realization',
                                'path': 'realization-engine/mission-02/skills/valiris-realizacion-visual/SKILL.md'},
 'valiris-soluciones-funcionales': {'engine': 'creative',
                                    'path': 'collection/skills/valiris-soluciones-funcionales/SKILL.md'}}

HEX40 = re.compile(r'^[0-9a-f]{40}$')
HEX64 = re.compile(r'^[0-9a-f]{64}$')
SCHEME = re.compile(r'^[A-Za-z][A-Za-z0-9+.-]*:')
ESCAPE = re.compile(r'\\([!"#$%&\'()*+,\-./:;<=>?@\[\]\\^_`{|}~])')


def sha_pair(path):
    size = path.stat().st_size
    sha = hashlib.sha256()
    blob = hashlib.sha1(b'blob ' + str(size).encode('ascii') + b'\0')
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            sha.update(chunk)
            blob.update(chunk)
    return size, sha.hexdigest(), blob.hexdigest()


def git_mode(path):
    return '100755' if path.stat().st_mode & stat.S_IXUSR else '100644'


def valid_relative(value):
    if not isinstance(value, str) or not value or '\\' in value:
        return False
    if any(ord(c) < 32 for c in value) or SCHEME.match(value):
        return False
    path = PurePosixPath(value)
    return (not path.is_absolute() and '..' not in path.parts
            and path.as_posix() == value and value not in ('.', '..'))


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def blank(text):
    """Mask examples without changing line positions."""
    return ''.join('\n' if c == '\n' else ' ' for c in text)


def visible_markdown(text, remove_inline=True):
    """Exclude fenced/indented code, comments and literal inline code.

    Links in blockquotes remain visible and are labelled separately. Quoted
    historical links cannot silently satisfy operational dependency checks.
    """
    out = []
    fence = None
    counts = {'fenced_blocks': 0, 'indented_code_lines': 0, 'inline_code_spans': 0}
    in_list = False
    for line in text.splitlines(keepends=True):
        content = re.sub(r'^ {0,3}(?:>[ \t]?)+', '', line)
        mark = re.match(r'^ {0,3}(`{3,}|~{3,})', content)
        if fence:
            out.append(blank(line))
            if mark and mark.group(1)[0] == fence[0] and len(mark.group(1)) >= fence[1]:
                tail = content[mark.end():].strip()
                if not tail:
                    fence = None
            continue
        if mark:
            fence = (mark.group(1)[0], len(mark.group(1)))
            counts['fenced_blocks'] += 1
            out.append(blank(line))
            continue
        if re.match(r'^ {0,3}(?:[-+*]|\d+[.)])\s', content):
            in_list = True
        elif content.strip() and not content.startswith((' ', '\t')):
            in_list = False
        if not in_list and re.match(r'^(?: {4}|\t)', content):
            counts['indented_code_lines'] += 1
            out.append(blank(line))
        else:
            out.append(line)
    visible = ''.join(out)
    visible = re.sub(r'<!--.*?(?:-->|\Z)', lambda m: blank(m.group()), visible, flags=re.S)
    visible = re.sub(r'<(pre|code)\b[^>]*>.*?</\1\s*>',
                     lambda m: blank(m.group()), visible, flags=re.S | re.I)
    if remove_inline:
        # A closing run must have exactly the opening run's length.
        pattern = re.compile(r'(?<![\\`])(`+)(?!`)(.*?)(?<!`)\1(?!`)', re.S)
        def remove(match):
            counts['inline_code_spans'] += 1
            return blank(match.group())
        visible = pattern.sub(remove, visible)
    return visible, counts


def normalized_label(label):
    return ' '.join(ESCAPE.sub(r'\1', label).split()).casefold()


def destination(text, start):
    """Read an inline destination, including angle paths and balanced ()."""
    pos = start
    while pos < len(text) and text[pos].isspace():
        pos += 1
    if pos >= len(text):
        return None
    if text[pos] == '<':
        end = pos + 1
        while end < len(text):
            if text[end] == '>' and text[end - 1] != '\\':
                return text[pos + 1:end], end + 1
            if text[end] == '\n':
                return None
            end += 1
        return None
    begin = pos
    depth = 0
    while pos < len(text):
        char = text[pos]
        if char == '\\' and pos + 1 < len(text):
            pos += 2
            continue
        if char == '(':
            depth += 1
        elif char == ')':
            if not depth:
                return text[begin:pos], pos
            depth -= 1
        elif char.isspace() and depth == 0:
            return text[begin:pos], pos
        pos += 1
    return None


class HTMLReferences(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.anchors = set()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get('id'):
            self.anchors.add(values['id'])
        if tag == 'a' and values.get('name'):
            self.anchors.add(values['name'])
        attribute = 'href' if tag in ('a', 'link') else 'src'
        if tag in ('a', 'link', 'img', 'source', 'audio', 'video', 'script') and values.get(attribute):
            self.links.append((values[attribute], self.getpos()[0], 'html-' + attribute))

    handle_startendtag = handle_starttag


def markdown_links(text):
    visible, counts = visible_markdown(text)
    originals = text.splitlines()
    links = []
    definitions = {}
    spans = []
    definition_pattern = re.compile(r'^ {0,3}(?:>\s*)?\[([^\]\n]+)\]:[ \t]*(.*)$', re.M)
    for match in definition_pattern.finditer(visible):
        found = destination(match.group(2) + ')', 0)
        if not found:
            continue
        target = found[0]
        line = visible.count('\n', 0, match.start()) + 1
        definitions.setdefault(normalized_label(match.group(1)), target)
        links.append((target, line, 'reference-definition'))
        spans.append(match.span())
    chars = list(visible)
    for start, end in spans:
        chars[start:end] = blank(visible[start:end])
    inline = ''.join(chars)
    pos = 0
    while pos < len(inline):
        start = inline.find('[', pos)
        if start < 0:
            break
        if start and inline[start - 1] == '\\':
            pos = start + 1
            continue
        depth, end = 1, start + 1
        while end < len(inline) and depth:
            if inline[end] == '\\':
                end += 2
                continue
            if inline[end] == '[':
                depth += 1
            elif inline[end] == ']':
                depth -= 1
            end += 1
        if depth:
            break
        label = inline[start + 1:end - 1]
        line = inline.count('\n', 0, start) + 1
        if end < len(inline) and inline[end] == '(':
            found = destination(inline, end + 1)
            if found:
                target, finish = found
                # The destination may be followed by a quoted title.
                tail = re.match(r'\s*(?:(?:"[^"]*"|\'[^\']*\'|\([^)]*\))\s*)?\)', inline[finish:])
                if tail:
                    links.append((target, line, 'inline'))
                    pos = finish + tail.end()
                    continue
        elif end < len(inline) and inline[end] == '[':
            closing = inline.find(']', end + 1)
            if closing >= 0:
                key = normalized_label(inline[end + 1:closing] or label)
                if key in definitions:
                    links.append((definitions[key], line, 'reference'))
                pos = closing + 1
                continue
        elif normalized_label(label) in definitions:
            links.append((definitions[normalized_label(label)], line, 'shortcut-reference'))
        pos = end
    parser = HTMLReferences()
    parser.feed(visible)
    links.extend(parser.links)
    for target, line, syntax in links:
        quoted = bool(re.match(r'^ {0,3}>', originals[line - 1])) if line <= len(originals) else False
        yield {'target': html.unescape(ESCAPE.sub(r'\1', target)),
               'line': line, 'syntax': syntax, 'quoted': quoted}


def markdown_anchors(text):
    visible, _ = visible_markdown(text, remove_inline=False)
    parser = HTMLReferences()
    parser.feed(visible)
    found = set(parser.anchors)
    headings = []
    lines = visible.splitlines()
    for index, line in enumerate(lines):
        content = re.sub(r'^ {0,3}(?:>[ \t]?)+', '', line)
        atx = re.match(r'^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$', content)
        if atx:
            headings.append(atx.group(1))
        elif index and re.match(r'^ {0,3}(?:=+|-+)\s*$', content):
            previous = re.sub(r'^ {0,3}(?:>[ \t]?)+', '', lines[index - 1]).strip()
            if previous and not re.match(r'^[#>|-]', previous):
                headings.append(previous)
    used = set()
    for heading in headings:
        heading = re.sub(r'!?\[([^]]+)\]\([^)]*\)', r'\1', heading)
        heading = re.sub(r'<[^>]+>', '', heading)
        heading = html.unescape(ESCAPE.sub(r'\1', heading)).strip().lower()
        base = re.sub(r'[^\w\- ]', '', heading, flags=re.UNICODE).replace(' ', '-')
        candidate, suffix = base, 0
        while candidate in used:
            suffix += 1
            candidate = base + '-' + str(suffix)
        used.add(candidate)
        found.add(candidate)
    return found


def frontmatter_name(text):
    match = re.match(r'\A---\s*\n(.*?)\n---\s*(?:\n|$)', text, re.S)
    if not match:
        raise ValueError('Missing frontmatter')
    fields = re.findall(r'^name:\s*(.*?)\s*$', match.group(1), re.M)
    if len(fields) != 1:
        raise ValueError('Expected exactly one scalar name field')
    value = fields[0]
    if value.startswith('"'):
        value = json.loads(value)
    elif value.startswith("'") and value.endswith("'"):
        value = value[1:-1].replace("''", "'")
    if not isinstance(value, str) or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', value):
        raise ValueError('Invalid skill name')
    if not re.search(r'^description:\s*\S', match.group(1), re.M):
        raise ValueError('Missing description')
    return value


def verify(root):
    original_root = Path(root).absolute()
    root = original_root.resolve()
    errors, warnings, quoted_issues = [], [], []
    counts = {'manifest_files': 0, 'hashed_files': 0, 'bytes': 0,
              'canonical_package_files': 0, 'catalog_skills': 0,
              'markdown_files': 0, 'local_links': 0, 'external_links': 0,
              'quoted_local_links': 0, 'checked_anchors': 0,
              'excluded_fenced_blocks': 0, 'excluded_indented_code_lines': 0,
              'excluded_inline_code_spans': 0}

    def error(code, message, **context):
        errors.append({'code': code, 'message': message, **context})

    def finish():
        return {'schema_version': 1, 'status': 'PASS' if not errors else 'FAIL',
                'passed': not errors, 'root': str(root), 'counts': counts,
                'errors': errors, 'warnings': warnings,
                'historical_quoted_reference_issues': quoted_issues,
                'canonical_revisions': {'creative': CREATIVE_COMMIT, 'realization': REALIZATION_COMMIT},
                'scope': 'Exact inventory, sizes, SHA-256, Git executable modes, declared original Git blobs, pinned full twelve skill packages, catalog and all distributed Markdown dependencies.',
                'markdown_scope': 'Inline, image, reference and HTML href/src links outside fenced/indented/literal code and comments; quoted historical references reported separately. Markdown headings and explicit HTML anchors checked. External URLs are not fetched.',
                'limits': ['Self-contained verification is not a cryptographic signature of the publisher.',
                           'Administrative projections are checked against preserved original bytes; their editorial justification still requires human or agent review.',
                           'No native-host discovery, activation, application runtime, arbitrary code dependency, creative efficacy or human accessibility claim.',
                           'The bounded standard-library Markdown parser is not a complete CommonMark renderer. Unsupported non-Markdown fragments are reported, not silently certified.']}

    if original_root.is_symlink() or not root.is_dir():
        error('security.root', 'Distribution root must be a real directory, not a symlink.')
        return finish()
    actual = set()
    for current, dirs, filenames in os.walk(root, followlinks=False):
        for name in list(dirs) + filenames:
            path = Path(current) / name
            relative = path.relative_to(root).as_posix()
            mode = path.lstat().st_mode
            if stat.S_ISLNK(mode):
                error('security.symlink', 'Symlinks are not permitted in the distribution.', path=relative)
                if name in dirs:
                    dirs.remove(name)
            elif stat.S_ISREG(mode):
                actual.add(relative)
            elif not stat.S_ISDIR(mode):
                error('security.special-file', 'Non-regular filesystem entry.', path=relative)
    if 'DISTRIBUTION.json' not in actual:
        error('manifest.missing', 'DISTRIBUTION.json is missing or unsafe.')
        return finish()
    try:
        manifest = read_json(root / 'DISTRIBUTION.json')
        if not isinstance(manifest, dict) or type(manifest.get('schema_version')) is not int or manifest['schema_version'] != 1:
            raise ValueError('Expected schema_version 1')
        entries = manifest.get('files')
        if not isinstance(entries, list):
            raise ValueError('files must be a list')
    except (OSError, UnicodeError, ValueError, TypeError) as exc:
        error('manifest.invalid', str(exc))
        return finish()
    indexed, folded, digests = {}, {}, {}
    for entry in entries:
        if not isinstance(entry, dict):
            error('manifest.entry', 'Manifest entry must be an object.')
            continue
        relative = entry.get('path')
        if not valid_relative(relative):
            error('manifest.path', 'Unsafe or non-normalized manifest path.', path=relative)
            continue
        if relative == 'DISTRIBUTION.json':
            error('manifest.self-reference', 'Manifest must not include itself.')
            continue
        if relative in indexed:
            error('manifest.duplicate-path', 'Duplicate manifest path.', path=relative)
            continue
        if relative.casefold() in folded:
            error('manifest.case-collision', 'Paths collide on a case-insensitive filesystem.', path=relative, other=folded[relative.casefold()])
        folded[relative.casefold()] = relative
        indexed[relative] = entry
        if type(entry.get('bytes')) is not int or entry['bytes'] < 0:
            error('manifest.size', 'bytes must be a nonnegative integer.', path=relative)
        if not isinstance(entry.get('sha256'), str) or not HEX64.fullmatch(entry['sha256']):
            error('manifest.hash', 'Invalid SHA-256.', path=relative)
        if entry.get('mode') not in ('100644', '100755'):
            error('manifest.mode', 'Only regular Git modes 100644/100755 are supported.', path=relative)
        if not isinstance(entry.get('kind'), str) or not entry['kind']:
            error('manifest.kind', 'File kind is required.', path=relative)
        path = root / relative
        if relative not in actual or path.is_symlink() or not path.resolve().is_relative_to(root):
            error('integrity.missing', 'Declared regular file is missing or unsafe.', path=relative)
            continue
        try:
            size, sha256, blob = sha_pair(path)
        except OSError as exc:
            error('integrity.read', str(exc), path=relative)
            continue
        digests[relative] = (size, sha256, blob)
        counts['hashed_files'] += 1
        counts['bytes'] += size
        if size != entry.get('bytes'):
            error('integrity.size', 'File length differs from manifest.', path=relative, expected=entry.get('bytes'), actual=size)
        if sha256 != entry.get('sha256'):
            error('integrity.sha256', 'SHA-256 differs from manifest.', path=relative, expected=entry.get('sha256'), actual=sha256)
        if git_mode(path) != entry.get('mode'):
            error('integrity.mode', 'Git executable mode differs from manifest.', path=relative, expected=entry.get('mode'), actual=git_mode(path))
        if entry.get('kind') == 'byte-identical-source':
            if not valid_relative(entry.get('source')):
                error('provenance.source', 'Original requires its source path.', path=relative)
            if not isinstance(entry.get('source_commit'), str) or not HEX40.fullmatch(entry['source_commit']):
                error('provenance.commit', 'Original requires a fixed source commit.', path=relative)
            if blob != entry.get('source_git_blob'):
                error('provenance.blob', 'Original differs from declared Git blob.', path=relative, actual=blob)
            if sha256 != entry.get('source_sha256'):
                error('provenance.sha256', 'Original differs from declared source SHA-256.', path=relative, actual=sha256)
        elif 'projection' in str(entry.get('kind', '')):
            required = ('source', 'source_commit', 'source_git_blob', 'source_sha256')
            if any(not entry.get(key) for key in required):
                error('provenance.projection', 'Projection lacks explicit original provenance.', path=relative)
            elif not HEX64.fullmatch(str(entry['source_sha256'])) or not HEX40.fullmatch(str(entry['source_git_blob'])):
                error('provenance.projection-hash', 'Projection original hashes are invalid.', path=relative)
    counts['manifest_files'] = len(indexed)
    for relative, entry in indexed.items():
        if 'projection' not in str(entry.get('kind', '')):
            continue
        preserved = entry.get('original_preserved_at')
        if not valid_relative(preserved) or preserved == relative:
            error('provenance.projection-original', 'Projection must point to a separate preserved original within the distribution.', path=relative)
        elif preserved not in indexed or preserved not in digests:
            error('provenance.projection-original', 'Preserved projection original is missing or unlisted.', path=relative, original=preserved)
        elif (digests[preserved][1] != entry.get('source_sha256')
              or digests[preserved][2] != entry.get('source_git_blob')):
            error('provenance.projection-original-hash', 'Preserved original differs from the projection source identity.', path=relative, original=preserved)
    for relative in sorted(actual - set(indexed) - {'DISTRIBUTION.json'}):
        error('inventory.extra', 'Regular file is not declared in manifest.', path=relative)
    for relative in ENTRY_FILES:
        if relative not in indexed:
            error('entry.missing', 'Required integrated entry is not declared.', path=relative)
    for relative, expected in CANONICAL_FILES.items():
        entry = indexed.get(relative, {})
        if relative not in digests:
            error('canonical.missing', 'Canonical skill package file is missing.', path=relative)
            continue
        counts['canonical_package_files'] += 1
        if digests[relative][2] != expected['blob']:
            error('canonical.blob', 'Canonical skill package file differs from the approved original.', path=relative, expected=expected['blob'], actual=digests[relative][2])
        if entry.get('kind') != 'byte-identical-source' or entry.get('source') != relative:
            error('canonical.provenance', 'Skill package must remain an original at its canonical path.', path=relative)
        if entry.get('mode') != expected['mode']:
            error('canonical.mode', 'Canonical skill package mode differs.', path=relative)
    if 'catalog.json' in actual:
        try:
            catalog = read_json(root / 'catalog.json')
            skills = catalog.get('skills') if isinstance(catalog, dict) else None
            if not isinstance(skills, list):
                raise ValueError('catalog.json must contain skills[]')
            counts['catalog_skills'] = len(skills)
            if len(skills) != 12:
                error('catalog.count', 'Expected exactly twelve catalog entries.', actual=len(skills))
            names, paths = set(), set()
            for item in skills:
                if not isinstance(item, dict):
                    error('catalog.entry', 'Skill entry must be an object.')
                    continue
                name, relative = item.get('name'), item.get('path')
                if not isinstance(name, str) or name not in EXPECTED_SKILLS:
                    error('catalog.name', 'Unknown or missing specialization name.', name=name)
                    continue
                if name in names:
                    error('catalog.duplicate-name', 'Duplicate specialization name.', name=name)
                names.add(name)
                if not valid_relative(relative):
                    error('catalog.path', 'Unsafe or missing specialization path.', name=name, path=relative)
                    continue
                if relative in paths:
                    error('catalog.duplicate-path', 'Duplicate specialization path.', path=relative)
                paths.add(relative)
                expected = EXPECTED_SKILLS[name]
                if relative != expected['path'] or item.get('engine') != expected['engine']:
                    error('catalog.identity', 'Specialization path or engine differs from canonical identity.', name=name, path=relative)
                if relative not in actual or relative not in indexed:
                    error('catalog.missing', 'Catalog specialization is unavailable.', name=name, path=relative)
                    continue
                try:
                    declared_name = frontmatter_name((root / relative).read_text(encoding='utf-8'))
                    if declared_name != name:
                        error('catalog.frontmatter-name', 'Catalog and SKILL metadata disagree.', name=name, actual=declared_name)
                except (OSError, UnicodeError, ValueError) as exc:
                    error('catalog.frontmatter', str(exc), path=relative)
            if names != set(EXPECTED_SKILLS):
                error('catalog.names', 'Canonical specialization set is incomplete.', missing=sorted(set(EXPECTED_SKILLS) - names))
        except (OSError, UnicodeError, ValueError, TypeError) as exc:
            error('catalog.invalid', str(exc))
    anchors = {}
    unchecked_fragments = []
    for relative in sorted(actual):
        if not relative.lower().endswith('.md'):
            continue
        source = root / relative
        try:
            text = source.read_text(encoding='utf-8')
        except (OSError, UnicodeError) as exc:
            error('markdown.read', str(exc), path=relative)
            continue
        counts['markdown_files'] += 1
        _, excluded = visible_markdown(text)
        counts['excluded_fenced_blocks'] += excluded['fenced_blocks']
        counts['excluded_indented_code_lines'] += excluded['indented_code_lines']
        counts['excluded_inline_code_spans'] += excluded['inline_code_spans']
        for link in markdown_links(text):
            target = link['target']
            context = {'source': relative, **link}
            issue = None
            try:
                parsed = urlsplit(target)
            except ValueError as exc:
                issue = ('markdown.invalid-target', str(exc))
                parsed = None
            if parsed and (parsed.scheme or parsed.netloc):
                if parsed.scheme.lower() == 'file' or re.match(r'^[A-Za-z]:', target):
                    issue = ('markdown.host-path', 'Host-specific file path is not a portable dependency.')
                else:
                    counts['external_links'] += 1
                    continue
            if parsed and not issue:
                counts['quoted_local_links' if link['quoted'] else 'local_links'] += 1
                filename = unquote(parsed.path)
                fragment = unquote(parsed.fragment)
                if '\\' in filename or PurePosixPath(filename).is_absolute():
                    issue = ('markdown.absolute-path', 'Absolute or platform-specific local link.')
                else:
                    candidate = (source.parent / filename).resolve() if filename else source
                    if not candidate.is_relative_to(root):
                        issue = ('markdown.escape', 'Local link escapes the distribution root.')
                    elif not candidate.exists():
                        issue = ('markdown.missing-path', 'Local link target is missing.')
                    elif fragment and candidate.is_file():
                        suffix = candidate.suffix.lower()
                        if suffix in ('.md', '.html', '.htm'):
                            key = candidate.relative_to(root).as_posix()
                            if key not in anchors:
                                body = candidate.read_text(encoding='utf-8')
                                if suffix == '.md':
                                    anchors[key] = markdown_anchors(body)
                                else:
                                    parser = HTMLReferences()
                                    parser.feed(body)
                                    anchors[key] = parser.anchors
                            counts['checked_anchors'] += 1
                            if fragment not in anchors[key]:
                                issue = ('markdown.missing-anchor', 'Fragment has no observed Markdown heading or explicit HTML anchor.')
                        else:
                            unchecked_fragments.append(context)
            if issue:
                code, message = issue
                detail = {'code': code, 'message': message, **context}
                if link['quoted']:
                    quoted_issues.append(detail)
                else:
                    errors.append(detail)
    if unchecked_fragments:
        warnings.append({'code': 'markdown.unchecked-fragments', 'message': 'Fragments of non-Markdown/non-HTML resources were not verified.', 'references': unchecked_fragments})
    if quoted_issues:
        warnings.append({'code': 'markdown.quoted-history', 'message': 'Unresolved quoted references are preserved and listed; they were not counted as working operational links.', 'count': len(quoted_issues)})
    return finish()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('--json', type=Path, dest='report', help='Write report outside the inspected distribution')
    args = parser.parse_args(argv)
    if args.report and args.report.resolve().is_relative_to(args.root.resolve()):
        parser.error('--json must be outside the distribution to keep the inspected files unchanged')
    try:
        result = verify(args.root)
    except (OSError, UnicodeError, ValueError, TypeError, KeyError) as exc:
        result = {'schema_version': 1, 'status': 'FAIL', 'passed': False,
                  'errors': [{'code': 'verification.unreadable', 'message': str(exc)}]}
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(rendered, encoding='utf-8')
    print(rendered, end='')
    return 0 if result['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
