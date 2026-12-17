"""Expand Paperback's nested rules for WebViews without native CSS nesting.

Only the three modules listed in build.py use this subset. Declarations must
precede nested rules. Quoted SVG data and comments are opaque to the parser.
"""
import re
from textwrap import indent

TOKEN = re.compile(r'''/\*.*?\*/|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|[{};]''', re.S)


def flatten(css):
    tokens = iter(TOKEN.finditer(css))
    pos = 0

    def block(parent='', depth=0):
        nonlocal pos
        result, declarations = [], []
        start = pos

        def flush():
            if declarations:
                if not parent:
                    raise ValueError('Expected a selector before declarations')
                result.append(parent + ' {\n' + indent('\n'.join(declarations), '  ') + '\n}')
                declarations.clear()

        for token in tokens:
            if len(token[0]) != 1:
                continue
            head = css[start:token.start()].strip()
            pos = start = token.end()
            if token[0] == ';':
                if result:
                    raise ValueError('Move declarations before nested rules: ' + head)
                declarations.append(head + ';')
                continue
            flush()
            while head.startswith('/*'):
                comment, head = head.split('*/', 1)
                result.append(comment + '*/')
                head = head.strip()
            if token[0] == '}':
                if head or not depth:
                    raise ValueError('Unexpected end of rule: ' + head)
                return '\n\n'.join(result)
            if head.startswith('@media '):
                inner = block(parent, depth + 1)
                result.append(head + ' {\n' + indent(inner, '  ') + '\n}')
            else:
                if parent:
                    if head.startswith('>'):
                        head = '& ' + head
                    if not head.startswith('&'):
                        raise ValueError('Expected explicit nesting: ' + head)
                    head = head.replace('&', ':is(' + parent + ')')
                result.append(block(head, depth + 1))
            start = pos
        if depth or css[start:].strip():
            raise ValueError('Incomplete CSS block')
        return '\n\n'.join(result) + '\n'

    return block()
