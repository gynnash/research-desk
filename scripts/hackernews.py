"""Bounded Hacker News keyword discovery for approved original sources."""

from itertools import zip_longest
from math import ceil
import re
from urllib.parse import urlencode, urlsplit

import offline as store
from sources import ARXIV_ID, SourceError, approved_hosts, validate_url


SEARCH_URL = 'https://hn.algolia.com/api/v1/search'
SEARCH_HOSTS = frozenset({'hn.algolia.com'})
DISCUSSION_HOST = 'news.ycombinator.com'
ARXIV_HOSTS = frozenset({'arxiv.org', 'export.arxiv.org', 'www.arxiv.org'})
STORY_ID = re.compile(r'[1-9][0-9]*\Z')


def _original_url(value, allowed_hosts):
    url = validate_url(value, allowed_hosts)
    parts = urlsplit(url)
    host = parts.hostname
    if host in SEARCH_HOSTS or host == DISCUSSION_HOST or host.endswith('.' + DISCUSSION_HOST):
        raise SourceError('Hacker News story must link to an external original')
    if host == 'huggingface.co' and not parts.path.startswith('/blog/'):
        raise SourceError('Hacker News Hugging Face link must point to a blog article')
    if host in ARXIV_HOSTS:
        route, _, identifier = parts.path.removeprefix('/').rstrip('/').partition('/')
        if route == 'pdf':
            identifier = identifier.removesuffix('.pdf')
        if route not in {'abs', 'pdf', 'html'} or not identifier.isascii() or not ARXIV_ID.fullmatch(identifier):
            raise SourceError('Hacker News arXiv link requires a valid paper identifier')
        return validate_url('https://arxiv.org/abs/' + identifier.lower(), allowed_hosts)
    try:
        return store.canonical_url(url)
    except ValueError as exc:
        raise SourceError('Invalid Hacker News original URL') from exc


def _story(hit, start, end, allowed_hosts):
    if not isinstance(hit, dict):
        raise SourceError('Hacker News hit must be a story object')
    tags, identifier, timestamp = hit.get('_tags'), hit.get('objectID'), hit.get('created_at_i')
    if (hit.get('parent_id') is not None
            or (tags is not None and (not isinstance(tags, list) or 'story' not in tags or 'comment' in tags))
            or not isinstance(identifier, str) or not STORY_ID.fullmatch(identifier)
            or type(timestamp) is not int or not start <= timestamp < end):
        raise SourceError('Hacker News hit must identify a top-level story in the requested window')
    return (_original_url(hit.get('url'), allowed_hosts),
            'https://' + DISCUSSION_HOST + '/item?id=' + identifier)


def search(fetcher, keywords, start, end, limit, allowed_hosts, status) -> dict[str, list[str]]:
    """Return ordered original URLs and their discussion links from one page per keyword."""
    allowed_hosts = approved_hosts(allowed_hosts)
    start, end = ceil(start.timestamp()), ceil(end.timestamp())
    status.update(entry_url=SEARCH_URL, status='failed', discovered=0, complete_window=False,
                  coverage='community_keyword_search_window_unproven', requested_urls=[],
                  search_response_hashes={}, search_errors={}, rejected_search_hits=0)
    errors = status.setdefault('error_types', [])
    groups, discussions = [], {}

    for keyword in dict.fromkeys(word.strip() for word in keywords):
        if not keyword:
            continue
        request = SEARCH_URL + '?' + urlencode({
            'query': keyword, 'tags': 'story', 'hitsPerPage': limit,
            'numericFilters': 'created_at_i>=%d,created_at_i<%d' % (start, end),
        })
        status['requested_urls'].append(request)
        try:
            response = fetcher.fetch_json(request)
            if not isinstance(response, dict):
                raise SourceError('Hacker News search response must be an object')
            final = urlsplit(validate_url(response.get('url'), SEARCH_HOSTS))
            if final._replace(query='').geturl() != SEARCH_URL:
                raise SourceError('Unexpected Hacker News search endpoint')
            payload = response.get('json')
            hits = payload.get('hits') if isinstance(payload, dict) else None
            if not isinstance(hits, list):
                raise SourceError('Hacker News search response is missing its hit list')
            status['search_response_hashes'][request] = response.get('sha256') or store.digest(payload)
        except Exception as exc:
            error_type = type(exc).__name__
            errors.append(error_type)
            status['search_errors'][request] = error_type
            continue

        status['status'] = 'truncated'
        originals = {}
        for hit in hits[:limit]:
            try:
                url, discussion = _story(hit, start, end, allowed_hosts)
            except SourceError:
                status['rejected_search_hits'] += 1
                continue
            originals[url] = None
            discussions.setdefault(url, {})[discussion] = None
        groups.append(originals)

    status['discovered'] = len(discussions)
    if status['status'] == 'failed' and status['search_errors']:
        status['error_type'] = errors[-1]
    ordered = dict.fromkeys(url for row in zip_longest(*groups) for url in row if url is not None)
    return {url: list(discussions[url]) for url in list(ordered)[:limit]}
