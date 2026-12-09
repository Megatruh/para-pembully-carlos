#!/usr/bin/env python3
"""
Template exploit/script pembantu.

Cara pakai:
    1. Copy file ini, rename sesuai soal (misal: exploit_vuln.py)
    2. Isi bagian TARGET / PAYLOAD
    3. Jalankan: python3 exploit_vuln.py LOCAL|REMOTE
"""

import sys
from pwn import *  # pip install pwntools

context.log_level = "info"

HOST = "localhost"
PORT = 1337


def start():
    if len(sys.argv) > 1 and sys.argv[1] == "REMOTE":
        return remote(HOST, PORT)
    return process("./chall")


def main():
    io = start()

    # --- Payload di sini ---
    io.recvuntil(b"> ")
    io.sendline(b"payload")

    io.interactive()


if __name__ == "__main__":
    main()
