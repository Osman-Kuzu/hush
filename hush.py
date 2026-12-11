"""hush

Secrets should not land in a prompt, a log, or a commit. hush rewrites them to [redacted].

Standard library only. No network calls.
"""
import re
import sys

_TOKEN = [
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----")),
    ("aws-access-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("github-pat", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("github-token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("api-key", re.compile(r"\bsk-[A-Za-z0-9]{20,}\b")),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("bearer", re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._\-]{8,}")),
]
_ASSIGN = re.compile(
    r"(?i)\b(password|passwd|secret|api[_-]?key|token)\b(\s*[:=]\s*)(\S+)"
)


def redact(text):
    hits = []

    def mark(label):
        def repl(_m, label=label):
            hits.append(label)
            return "[redacted]"

        return repl

    out = text
    for label, pat in _TOKEN:
        out = pat.sub(mark(label), out)

    def assign_repl(m):
        hits.append("assignment")
        return m.group(1) + m.group(2) + "[redacted]"

    out = _ASSIGN.sub(assign_repl, out)
    return out, hits


def _read(argv):
    if len(argv) > 1:
        raise SystemExit("usage: python hush.py [file]")
    if len(argv) == 1:
        try:
            with open(argv[0], encoding="utf-8") as f:
                return f.read()
        except OSError as e:
            sys.stderr.write(f"hush: {e}\n")
            raise SystemExit(2)
    return sys.stdin.read()


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("-h", "--help"):
        print("usage: python hush.py [file]")
        return 0
    text = _read(argv)
    out, hits = redact(text)
    sys.stdout.write(out)
    if hits:
        names = ", ".join(hits)
        sys.stderr.write(f"hush: {len(hits)} redacted ({names})\n")
        return 1
    sys.stderr.write("hush: clean\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
