"""Launch the existing CyberAware Streamlit app on a free local port.

This does not change any model, data, or application UI code.
"""
from __future__ import annotations

import socket
import subprocess
import sys
from pathlib import Path

HOST = '127.0.0.1'
FIRST_PORT = 8515
LAST_PORT = 8565


def find_free_port(first: int = FIRST_PORT, last: int = LAST_PORT) -> int:
    for port in range(first, last + 1):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as candidate:
            try:
                candidate.bind((HOST, port))
            except OSError:
                continue
            return port
    raise RuntimeError(f'No available port between {first} and {last}.')


def main() -> int:
    try:
        port = find_free_port()
    except RuntimeError as exc:
        print(f'ERROR: {exc}')
        print('Please close old CyberAware / Streamlit windows and try again.')
        return 1

    print('=' * 58)
    print('CYBERAWARE INSIGHT LAB — V5.1')
    print(f'Local address: http://{HOST}:{port}')
    if port != FIRST_PORT:
        print(f'Note: Port {FIRST_PORT} is already in use. Switching to {port}.')
    print('Leave this window open while using CyberAware.')
    print('Press Ctrl+C to stop the app.')
    print('=' * 58, flush=True)

    app_path = Path(__file__).with_name('app.py')
    cmd = [
        sys.executable, '-m', 'streamlit', 'run', str(app_path),
        '--server.address', HOST,
        '--server.port', str(port),
        '--server.headless', 'false',
    ]
    try:
        return subprocess.call(cmd, cwd=str(app_path.parent))
    except KeyboardInterrupt:
        print('\nCyberAware stopped.')
        return 0


if __name__ == '__main__':
    raise SystemExit(main())
