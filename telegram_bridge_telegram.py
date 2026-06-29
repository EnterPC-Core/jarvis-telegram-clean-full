#!/usr/bin/env python3
"""Telegram Bot API transport helpers for Jarvis bridge."""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request


class NetworkError(Exception):
    pass


def encode_tg_value(value):
    if isinstance(value, str):
        return urllib.parse.quote(value, safe='') if not (value.startswith('[') or value.startswith('{')) else value
    if isinstance(value, (list, tuple, dict)):
        return json.dumps(value, ensure_ascii=False)
    return urllib.parse.quote(str(value), safe='')


def post_form(url: str, data: dict, timeout: int) -> str:
    parts = [f'{k}={encode_tg_value(v)}'.encode() for k, v in data.items()]
    body = b'&'.join(parts)
    req = urllib.request.Request(url, data=body, headers={'Content-Type': 'application/x-www-form-urlencoded'})
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return response.read().decode()


def bot_api_url(token: str) -> str:
    return f'https://api.telegram.org/bot{token}'


def tg_call(token: str, method: str, data=None):
    timeout = 35 if method == 'getUpdates' else 60
    api_url = bot_api_url(token)
    try:
        response_text = post_form(f'{api_url}/{method}', data or {}, timeout)
    except urllib.error.URLError as exc:
        raise NetworkError(f'Telegram network: {type(exc).__name__}: {exc}')
    except Exception as exc:
        raise NetworkError(f'Telegram request: {type(exc).__name__}: {exc}')
    try:
        return json.loads(response_text)
    except Exception:
        return {'ok': False, 'description': 'Invalid JSON response'}
