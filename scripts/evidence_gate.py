"""Deterministically bind literal excerpts to already-captured original text."""
import re
from collections.abc import Mapping


def normalize(text):
    return ' '.join(text.split()) if isinstance(text, str) else ''


def literal_quote(quote, source_text):
    quote = normalize(quote)
    return bool(quote and quote in normalize(source_text))


def valid_quotes(entries, sources, id_key='evidence_id'):
    """Drop unsupported structures and exact-quote failures; never fill a missing quotation."""
    result, seen = [], set()
    if not isinstance(entries, list) or not isinstance(sources, Mapping):
        return result
    for entry in entries:
        if not isinstance(entry, Mapping):
            continue
        identity, quote = entry.get(id_key), normalize(entry.get('quote'))
        if (not isinstance(identity, str) or identity not in sources or (identity, quote) in seen
                or not literal_quote(quote, sources[identity])):
            continue
        seen.add((identity, quote))
        result.append({id_key: identity, 'quote': quote})
    return result


def plain_markdown(text):
    """Display untrusted prose/quotes as text rather than source links or HTML."""
    return re.sub(r'([\\\x60*_{}\[\]<>()#!~|])', r'\\\1', normalize(text))
