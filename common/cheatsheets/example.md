# Cheatsheet Crypto

Referensi cepat untuk kategori cryptography. Cek dulu sebelum mengerjakan soal.

## Encoding Dasar

```bash
# Base64
echo -n "teks" | base64
echo "dGVrcw==" | base64 -d

# Hex
echo -n "teks" | xxd -p
echo "74657874" | xxd -r -p

# URL encode
echo -n "a b&c" | python3 -c "import urllib.parse,sys; print(urllib.parse.quote(sys.stdin.read()))"
```

## XOR

```python
ct = bytes.fromhex("...")
key = b"key"
pt = bytes(c ^ key[i % len(key)] for i, c in enumerate(ct))
print(pt)
```

## Python one-liner berguna

```python
# Decode banyak encoding sekaligus
import base64
s = "..."
for _ in range(10):
    try:
        s = base64.b64decode(s)
    except Exception:
        break
print(s)
```

## RSA — hal yang sering dicek

- `e` kecil + `m` kecil → coba `m = c^(1/e)` langsung
- `e` dan `phi` tidak coprime → `e` bukan coprime dengan `phi(n)`
- `p` dan `q` berdekatan → `fermat factorization`
- `n` bisa difactor di factordb.com
