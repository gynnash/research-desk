"""Bounded, read-only client for the official X user and post APIs."""

from datetime import datetime
from http.client import HTTPException
import json
import re
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener


ORIGIN = 'https://api.x.com'
PAGE_SIZE = 25
MAX_LOOKUP_IDS = 100
MAX_RESPONSE_BYTES = 24_000_000
POST_FIELDS = 'created_at,note_post,text'
HANDLE = re.compile(r'[A-Za-z0-9_]{1,15}')
ID = re.compile(r'[1-9][0-9]{0,18}')
PAGE_TOKEN = re.compile(r'[A-Za-z0-9_-]{1,512}={0,6}')
UTC_TIMESTAMP = re.compile(r'[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]{1,9})?(?:Z|\+00:00)')
RESOURCE_PROBLEMS = {
    f'https://{host}/2/problems/{problem}': problem
    for host in ('api.x.com', 'api.twitter.com')
    for problem in ('resource-not-found', 'not-authorized-for-resource')
}
HTTP_CODES = {401: 'authentication_failed', 402: 'credits_required',
              403: 'access_denied', 429: 'rate_or_quota_limit'}


class XError(Exception):
    """Expose a stable code and optional HTTP status without remote details."""

    def __init__(self, code, status=None):
        self.code = code
        self.status = status
        super().__init__(code)


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _matches(pattern, value):
    return isinstance(value, str) and pattern.fullmatch(value) is not None


def _timestamp(value, error):
    if not _matches(UTC_TIMESTAMP, value):
        raise XError(error)
    try:
        datetime.fromisoformat(value[:19])
    except ValueError:
        raise XError(error) from None


def _usable_text(value):
    if not isinstance(value, str) or not value.strip():
        return False
    try:
        value.encode('utf-8')
    except UnicodeError:
        return False
    return True


def _problems(payload):
    errors = payload.get('errors', [])
    if not isinstance(errors, list) or any(not isinstance(error, dict) for error in errors):
        raise XError('invalid_api_response')
    return errors


def _bad_pagination_token(payload):
    for problem in [payload, *_problems(payload)]:
        parameters = problem.get('parameters')
        if (problem.get('parameter') == 'pagination_token'
                or isinstance(parameters, dict) and 'pagination_token' in parameters):
            return True
    return False


def _resource_problem(error):
    kind = error.get('type')
    if not isinstance(kind, str):
        return None
    problem = RESOURCE_PROBLEMS.get(kind)
    if problem == 'not-authorized-for-resource':
        detail = error.get('detail', '')
        if not isinstance(detail, str) or 'client ip not allowed' in detail.lower():
            return None
    return problem


def _missing_account(error, handle):
    identifier = error.get('value', error.get('resource_id'))
    return (_resource_problem(error) == 'resource-not-found' and error.get('resource_type') == 'user'
            and _matches(HANDLE, identifier) and identifier.lower() == handle.lower()
            and error.get('parameter', 'username') == 'username')


def _unavailable_post_id(error):
    if (_resource_problem(error) is None or error.get('resource_type') not in ('post', 'tweet')
            or error.get('parameter', 'ids') not in ('id', 'ids')):
        return None
    identifier = error.get('resource_id', error.get('value'))
    if _matches(ID, identifier) and error.get('value', identifier) == identifier:
        return identifier
    return None


def _post_id(item):
    if not isinstance(item, dict) or not _matches(ID, item.get('id')):
        raise XError('invalid_post')
    return item['id']


def _edit_history(item, identifier):
    history = item.get('edit_history_post_ids', item.get('edit_history_tweet_ids', [identifier]))
    if (not isinstance(history, list) or not 1 <= len(history) <= 6
            or any(not _matches(ID, version) for version in history)
            or len(set(history)) != len(history) or identifier not in history):
        raise XError('invalid_edit_history')
    return history


def _post(item, identifier):
    text = item.get('text')
    note = item.get('note_post')
    if note is None:
        note = item.get('note_tweet')
    if note is not None:
        # A malformed long-post body must not be stored as its shortened preview.
        text = note.get('text') if isinstance(note, dict) else None
    if not _usable_text(text):
        raise XError('invalid_post')
    created_at = item.get('created_at')
    _timestamp(created_at, 'invalid_post_timestamp')
    return {'id': identifier, 'text': text, 'created_at': created_at}


def _edited_post(item, identifier, history):
    record = _post(item, identifier)
    if len(history) > 1:
        record.update(canonical_id=history[0], url_id=history[-1])
    return record


def _http_error(status):
    code = 'redirect_rejected' if 300 <= status < 400 else HTTP_CODES.get(status, 'http_error')
    return XError(code, status)


class XClient:
    def __init__(self, token, opener=None):
        if not isinstance(token, str) or not token:
            raise XError('missing_bearer_token')
        if len(token) > 8192 or any(not 33 <= ord(character) <= 126 for character in token):
            raise XError('invalid_bearer_token')
        self._token = token
        self._opener = build_opener(_NoRedirect()) if opener is None else opener

    def _read_json(self, response):
        content_type = response.headers.get('Content-Type', '').split(';', 1)[0].lower().strip()
        if content_type not in ('application/json', 'application/problem+json'):
            raise XError('unexpected_content_type')
        if response.headers.get('Content-Encoding', 'identity').strip().lower() not in ('', 'identity'):
            raise XError('unexpected_content_encoding')
        length = response.headers.get('Content-Length')
        if length is not None and (not length.isascii() or not length.isdecimal()
                                   or len(length) > 12 or int(length) > MAX_RESPONSE_BYTES):
            raise XError('response_too_large')
        raw = response.read(MAX_RESPONSE_BYTES + 1)
        if not isinstance(raw, bytes) or not 1 <= len(raw) <= MAX_RESPONSE_BYTES:
            raise XError('invalid_response_size')
        if len(self._token) >= 16 and self._token.encode('ascii') in raw:
            raise XError('credential_in_response')
        try:
            payload = json.loads(raw.decode('utf-8-sig'))
        except (UnicodeError, ValueError, RecursionError):
            raise XError('invalid_json') from None
        if not isinstance(payload, dict):
            raise XError('invalid_api_response')
        return payload

    def _request(self, path, parameters, *, resource_errors=False):
        url = ORIGIN + path + '?' + urlencode(parameters)
        request = Request(url, headers={'Accept': 'application/json', 'Accept-Encoding': 'identity'}, method='GET')
        request.add_unredirected_header('Authorization', 'Bearer ' + self._token)
        response = None
        try:
            open_request = getattr(self._opener, 'open', self._opener)
            try:
                response = open_request(request, timeout=20)
            except HTTPError as error:
                response = error
            status = getattr(response, 'status', None) or response.getcode()
            if type(status) is not int or not 100 <= status <= 599:
                raise XError('invalid_http_status')
            if hasattr(response, 'geturl') and response.geturl() != url:
                raise XError('redirect_rejected', status)
            if status == 200:
                return self._read_json(response), status
            inspect_cursor = status == 400 and 'pagination_token' in parameters
            inspect_resource = resource_errors and status in (403, 404)
            if inspect_cursor or inspect_resource:
                try:
                    payload = self._read_json(response)
                    cursor_rejected = inspect_cursor and _bad_pagination_token(payload)
                except XError:
                    raise _http_error(status) from None
                if cursor_rejected:
                    raise XError('invalid_pagination_token', status)
            if inspect_resource:
                if 'errors' not in payload and 'data' not in payload:
                    payload = {'errors': [payload]}
                return payload, status
            raise _http_error(status)
        except (URLError, OSError, HTTPException):
            raise XError('network_error') from None
        finally:
            if response is not None:
                try:
                    response.close()
                except (OSError, HTTPException):
                    pass

    def lookup(self, handle):
        if not _matches(HANDLE, handle):
            raise XError('invalid_handle')
        payload, status = self._request('/2/users/by/username/' + handle, {'user.fields': 'protected'},
                                        resource_errors=True)
        errors = _problems(payload)
        if (status in (200, 404) and 'data' not in payload and len(errors) == 1
                and _missing_account(errors[0], handle)):
            raise XError('account_not_found', status)
        if status != 200:
            raise _http_error(status)
        if errors:
            raise XError('upstream_api_error')
        data = payload.get('data')
        if (not isinstance(data, dict) or not _matches(ID, data.get('id'))
                or type(data.get('protected')) is not bool):
            raise XError('invalid_user_response')
        username = data.get('username', handle)
        if not _matches(HANDLE, username) or username.lower() != handle.lower():
            raise XError('invalid_user_response')
        if data['protected']:
            raise XError('protected_account')
        return data['id']

    def page(self, user_id, *, since_id=None, until_id=None, start_time=None, pagination_token=None):
        if not _matches(ID, user_id):
            raise XError('invalid_user_id')
        if since_id is not None and start_time is not None:
            raise XError('conflicting_timeline_bounds')
        parameters = {'exclude': 'replies,retweets', 'max_results': PAGE_SIZE, 'post.fields': POST_FIELDS}
        if since_id is not None:
            if not _matches(ID, since_id):
                raise XError('invalid_since_id')
            parameters['since_id'] = since_id
        if until_id is not None:
            if not _matches(ID, until_id) or since_id is not None and int(since_id) >= int(until_id):
                raise XError('invalid_until_id')
            parameters['until_id'] = until_id
        if start_time is not None:
            _timestamp(start_time, 'invalid_start_time')
            parameters['start_time'] = start_time
        if pagination_token is not None:
            if not _matches(PAGE_TOKEN, pagination_token):
                raise XError('invalid_pagination_token')
            parameters['pagination_token'] = pagination_token
        payload, _ = self._request('/2/users/' + user_id + '/tweets', parameters)
        if _problems(payload):
            raise XError('partial_timeline' if 'data' in payload else 'upstream_api_error')
        meta = payload.get('meta')
        if not isinstance(meta, dict):
            raise XError('invalid_timeline_response')
        count = meta.get('result_count')
        data = payload.get('data', [] if type(count) is int and count == 0 else None)
        if not isinstance(data, list) or len(data) > PAGE_SIZE:
            raise XError('invalid_timeline_response')
        if 'result_count' in meta and (type(count) is not int or count != len(data)):
            raise XError('invalid_timeline_response')
        next_token = meta.get('next_token')
        if next_token is not None and (not _matches(PAGE_TOKEN, next_token) or next_token == pagination_token):
            raise XError('invalid_pagination_token')
        records, seen = [], set()
        for item in data:
            identifier = _post_id(item)
            if (since_id is not None and int(identifier) <= int(since_id)
                    or until_id is not None and int(identifier) >= int(until_id)):
                raise XError('post_outside_timeline_bounds')
            if identifier in seen:
                raise XError('duplicate_post_id')
            history = _edit_history(item, identifier)
            if history[-1] != identifier:
                raise XError('stale_post_version')
            records.append(_edited_post(item, identifier, history))
            seen.add(identifier)
        return records, next_token

    def recheck(self, post_ids):
        if (not isinstance(post_ids, (list, tuple)) or len(post_ids) > MAX_LOOKUP_IDS
                or any(not _matches(ID, identifier) for identifier in post_ids)):
            raise XError('invalid_post_ids')
        if not post_ids:
            return [], set()
        requested = set(post_ids)
        if len(requested) != len(post_ids):
            raise XError('invalid_post_ids')
        parameters = {'ids': ','.join(post_ids), 'post.fields': POST_FIELDS, 'expansions': 'edit_history_post_ids'}
        payload, status = self._request('/2/tweets', parameters, resource_errors=True)
        unavailable = set()
        for error in _problems(payload):
            identifier = _unavailable_post_id(error)
            if identifier not in requested or identifier in unavailable:
                raise _http_error(status) if status != 200 else XError('unconfirmed_post_availability')
            unavailable.add(identifier)

        data = payload.get('data', [])
        if not isinstance(data, list) or len(data) > len(requested):
            raise XError('invalid_post_lookup_response')
        if status != 200:
            if data or unavailable != requested:
                raise _http_error(status)
            return [], unavailable

        versions, histories = {}, {}
        for item in data:
            identifier = _post_id(item)
            history = _edit_history(item, identifier)
            matches = requested.intersection(history)
            if identifier in versions or not matches or matches.intersection(unavailable):
                raise XError('invalid_post_lookup_response')
            for requested_id in matches:
                if histories.setdefault(requested_id, history) != history:
                    raise XError('invalid_edit_history')
            versions[identifier] = item
        if (set(histories) | unavailable) != requested:
            raise XError('unconfirmed_post_availability')

        includes = payload.get('includes', {})
        if not isinstance(includes, dict):
            raise XError('invalid_post_lookup_response')
        expanded = includes.get('posts', includes.get('tweets', []))
        if not isinstance(expanded, list) or len(expanded) > 6 * MAX_LOOKUP_IDS:
            raise XError('invalid_post_lookup_response')
        for item in expanded:
            versions.setdefault(_post_id(item), item)

        records = []
        for identifier in post_ids:
            if identifier in unavailable:
                continue
            history = histories[identifier]
            latest = versions.get(history[-1])
            if latest is None:
                raise XError('missing_latest_post_version')
            records.append(_edited_post(latest, identifier, history))
        return records, unavailable
