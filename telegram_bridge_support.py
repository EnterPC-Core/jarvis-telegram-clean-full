#!/usr/bin/env python3
"""Shared infrastructure for telegram_bridge.py.

This module intentionally contains only low-risk, dependency-light helpers:
configuration readers, paths and logging primitives. Business logic remains in
telegram_bridge.py until it can be moved safely by layer.
"""

from __future__ import annotations

import os
from datetime import datetime, timezone

import os
from pathlib import Path

WORKSPACE_DIR = os.environ.get('JARVIS_WORKSPACE_DIR', '/opt/render/project/src/runtime')
Path(WORKSPACE_DIR).mkdir(parents=True, exist_ok=True)
LOG_FILE = f'{WORKSPACE_DIR}/telegram_bridge.log'
DEBUG_FILE = f'{WORKSPACE_DIR}/telegram_bridge.debug.log'
TOOL_LOG_FILE = f'{WORKSPACE_DIR}/telegram_bridge.tools.log'
OFFSET_FILE = f'{WORKSPACE_DIR}/telegram_bridge.offset'
MEMORY_FILE = f'{WORKSPACE_DIR}/telegram_bridge.memory.json'
TOPIC_FILE = f'{WORKSPACE_DIR}/telegram_bridge.topics.json'
SUMMARY_FILE = f'{WORKSPACE_DIR}/telegram_bridge.summary.json'
CHAT_INFO_FILE = f'{WORKSPACE_DIR}/telegram_bridge.chats.json'
PARTICIPANT_MEMORY_FILE = f'{WORKSPACE_DIR}/telegram_bridge.participants.json'


def env_int(name: str, default: int) -> int:
    try:
        return int(os.environ.get(name, default))
    except (TypeError, ValueError):
        return int(default)


def env_str(*names: str, default: str = '') -> str:
    for name in names:
        value = os.environ.get(name)
        if value:
            return value
    return default


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def log_line(path: str, line: str) -> None:
    try:
        with open(path, 'a', encoding='utf-8') as fh:
            fh.write(line + '\n')
    except Exception:
        pass


def bridge_log(line: str) -> None:
    log_line(LOG_FILE, line)

# Render/runtime overrides
WORKSPACE_DIR = os.environ.get('JARVIS_WORKSPACE_DIR', WORKSPACE_DIR)
