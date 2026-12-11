# hush

A secret in a prompt, a log, or a commit is already too late. hush rewrites the ones it knows before that happens.

```
python hush.py file.txt
```

```
aws AKIAIOSFODNN7EXAMPLE
password=hunter2
Authorization: Bearer abcdefghijklmnop
```

```
hush: 3 redacted (aws-access-key, bearer, assignment)
aws [redacted]
password=[redacted]
Authorization: [redacted]
```

Exit code is `1` when something was redacted, `0` when the file was clean. The count goes to stderr. The rewritten text goes to stdout. With no file argument, hush reads stdin.

It catches PEM private keys, AWS access keys (`AKIA` plus 16 characters), GitHub `github_pat_` and `ghp_`/`gho_`/`ghu_`/`ghs_`/`ghr_` tokens, `sk-` keys, Slack `xox` tokens, bearer tokens, and assignments of `password`, `passwd`, `secret`, `api_key`, or `token`.

```
python -m unittest test_hush.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): a pattern file, and catching the same secret a second time after the prefix is gone.
