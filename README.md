# Best One Line of Python

[![Best One Line of Python](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/museshiro/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/museshiro/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

[Best One Line of Python — bounty page](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) bounty on make.fun.

## The line

One line of Python that *is* your authenticator app: a working TOTP
(RFC 6238) code generator in pure stdlib — HMAC-SHA1, dynamic truncation,
zero-padded six digits, a fresh code every 30 seconds. No libraries, no
pip, no network. Paste it in a REPL and it prints the same code Google
Authenticator shows for the RFC test secret.

```python
print(f"{(lambda h:(int.from_bytes(h[(o:=h[-1]&15):o+4],'big')&0x7fffffff)%10**6)(__import__('hmac').new(b'12345678901234567890',__import__('struct').pack('>Q',int(__import__('time').time())//30),__import__('hashlib').sha1).digest()):06d}")
```

## Run

```bash
python3 main.py   # writes the line to /output/entry.txt
```

## Proof it runs

- With the time counter fixed to `1` (Unix time 59), the line prints
  `287082` — the six-digit form of RFC 6238's official test vector
  `94287082`.
- Run live, it prints exactly the code a reference multi-line TOTP
  implementation computes for the same 30-second window (verified
  `737360` == `737360`).
- The entry is 240 characters, inside the 1–500 gate.

See [DESIGN.md](DESIGN.md) for the idea and the verification details.
