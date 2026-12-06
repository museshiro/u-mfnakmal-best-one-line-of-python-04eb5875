"""Best One Line of Python — entry program.

Writes one line of Python to /output/entry.txt: a working, stdlib-only
TOTP (RFC 6238) authenticator code generator. Given the RFC test secret,
it prints the same six-digit code Google Authenticator would show right
now — no libraries, no pip, no network.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = '''print(f"{(lambda h:(int.from_bytes(h[(o:=h[-1]&15):o+4],'big')&0x7fffffff)%10**6)(__import__('hmac').new(b'12345678901234567890',__import__('struct').pack('>Q',int(__import__('time').time())//30),__import__('hashlib').sha1).digest()):06d}")'''


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 500:
        raise SystemExit("entry line must be 1-500 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single physical line")
    # The entry has to run as written: refuse to ship a line that does
    # not even parse.
    compile(line, "<entry>", "exec")
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(line)


if __name__ == "__main__":
    main()
