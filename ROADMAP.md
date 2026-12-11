# hush roadmap

## v1
- [x] Rewrite AWS keys, GitHub tokens, `sk-` keys, Slack tokens, bearer tokens, PEM private keys, and `password` / `secret` / `api_key` / `token` assignments to `[redacted]`
- [x] `python hush.py file` prints the redacted text and a count on stderr
- [x] `python -m unittest test_hush.py` passes

## Later
- [ ] A pattern file next to the script
- [ ] Redact the same secret when it shows up a second time without its prefix

## Not in this repository
- No network calls
- No third-party packages
