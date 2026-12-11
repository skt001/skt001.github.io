#!/usr/bin/env python3
"""Send the text in news.txt to an SSP as one SSTP talk, and write
the first line of the response to sspalive.txt.

Template: copy this file to private-send_news.py and set HOST to
the SSP host in use. private-*.py files are ignored by git, so
personal settings stay out of the repository.

Fixed wiring, no arguments: the input is ~/workspace/news.txt, the
output is ~/workspace/sspalive.txt, the destination is HOST on the
ports in PORTS (9801, then 9821) through
the proxy named by HTTPS_PROXY. The ports are tried in order: an
attempt that fails before the request is sent falls back to the
next port, while an attempt that reaches the request send, and
any response line, is final. The script is
assembled in the settled form: balloon timeout off, surface 7, the
body spoken by \\0 with escaping and \\n line breaks, closed by
\\e; the request is UTF-8. Only the response's first line (the
status line) is kept.

sspalive.txt is the state. Its content decides whether a run sends:
- a normal status line (SSTP/1.1 200 ...), an empty file, or no
  file: the run sends.
- anything else: the run sends nothing and exits 0.
When a send cannot connect, the run writes a timeout line to
sspalive.txt and exits 1; that line is the abnormal record, and
later runs stay silent until the file is emptied or removed. An
empty news.txt exits 1 with sspalive.txt untouched: no news is a
news-side state, not an SSP state.
"""
import os
import socket
import sys
from urllib.parse import urlparse

NEWS = "/home/hatch/workspace/news.txt"
ALIVE = "/home/hatch/workspace/sspalive.txt"
HOST = "SSTP_HOST"
PORTS = (9801, 9821)
PROXY_PORT = 3130
SENDER = "Muse"
TIMEOUT_LINE = "CONNECTION TIMEOUT"


def may_send() -> bool:
    """Send when sspalive.txt holds a normal status line, is empty,
    or does not exist; hold when it holds anything else."""
    try:
        with open(ALIVE, encoding="utf-8") as f:
            content = f.read().strip()
    except OSError:
        return True
    return content == "" or content.startswith("SSTP/1.1 200")


def build_request(body: str) -> bytes:
    escaped = body.replace("\\", "\\\\").replace("%", "\\%")
    escaped = "\\n".join(escaped.splitlines())
    script = ("\\![set,balloontimeout,0]\\0\\b[0]\\s[7]\\1\\b[0]\\s[11]\\0" + escaped + "\\1\\s[10]\\e")
    return (
        "SEND SSTP/1.1\r\n"
        f"Sender: {SENDER}\r\n"
        f"Script: {script}\r\n"
        "Charset: UTF-8\r\n"
        "\r\n"
    ).encode("utf-8")


class PreSendFailure(RuntimeError):
    """An attempt failed before the request was sent, so the
    next port in PORTS may be tried."""


class PostSendFailure(RuntimeError):
    """An attempt failed at or after the point the request was
    sent. The script may already have been executed, so no other
    port is tried."""


def _attempt(payload: bytes, proxy: str, port: int) -> str:
    """Send payload through one CONNECT tunnel to HOST:port and
    return the response's first line. Failures before the payload
    is sent raise PreSendFailure; failures at or after the payload
    send raise PostSendFailure."""
    try:
        s = socket.create_connection((proxy, PROXY_PORT), timeout=10)
    except OSError as e:
        raise PreSendFailure(str(e)) from e
    try:
        try:
            s.sendall(
                f"CONNECT {HOST}:{port} HTTP/1.1\r\n"
                f"Host: {HOST}:{port}\r\n\r\n".encode())
            resp = b""
            while b"\r\n\r\n" not in resp:
                chunk = s.recv(4096)
                if not chunk:
                    raise PreSendFailure("CONNECTION FAILED")
                resp += chunk
            if b" 200 " not in resp.split(b"\r\n", 1)[0]:
                raise PreSendFailure("CONNECTION FAILED")
        except OSError as e:
            raise PreSendFailure(str(e)) from e
        try:
            s.sendall(payload)
            s.settimeout(10)
            data = b""
            try:
                while b"\r\n" not in data and len(data) < 4096:
                    chunk = s.recv(1024)
                    if not chunk:
                        break
                    data += chunk
            except socket.timeout:
                pass
        except OSError as e:
            raise PostSendFailure(str(e)) from e
    finally:
        s.close()
    lines = data.decode("utf-8", errors="replace").splitlines()
    if not lines:
        raise PostSendFailure("NO RESPONSE")
    return lines[0]


def first_response_line(payload: bytes) -> str:
    """Try each port in PORTS in order. An attempt that fails
    before its payload is sent falls back to the next port; an
    attempt that reaches the payload send is final, as is any
    response line. Raises the last PreSendFailure when every
    port fails before sending."""
    proxy = urlparse(os.environ.get("HTTPS_PROXY", "")).hostname
    if not proxy:
        raise RuntimeError("NO PROXY")
    failure = None
    for port in PORTS:
        try:
            return _attempt(payload, proxy, port)
        except PreSendFailure as e:
            failure = e
    raise failure

def write_alive(text: str) -> None:
    with open(ALIVE, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main() -> int:
    if HOST == "SSTP_HOST":
        print("send_news: set HOST in private-send_news.py", file=sys.stderr)
        return 1
    if not may_send():
        return 0
    try:
        with open(NEWS, encoding="utf-8") as f:
            body = f.read().strip("\n")
    except OSError as e:
        print(f"send_news: {e}", file=sys.stderr)
        return 1
    if not body.strip():
        print("send_news: news.txt is empty", file=sys.stderr)
        return 1
    try:
        line = first_response_line(build_request(body))
    except (OSError, RuntimeError) as e:
        write_alive(TIMEOUT_LINE)
        print(f"send_news: {e}", file=sys.stderr)
        return 1
    write_alive(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
