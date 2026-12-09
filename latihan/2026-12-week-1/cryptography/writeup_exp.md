# Writeup: exp (Cryptography)

## Deskripsi

- **Kategori:** Cryptography
- **Soal:** exp
- **Server:** `nc host port` / file lampiran
- **Kesulitan:** Mudah

> Tulis di sini apa yang diberikan soal: deskripsi singkat, file attachment,
> dan tujuan (misalnya: dapatkan flag).

## Analisis

Jelaskan cara berpikirmu menyelesaikan soal ini:

- Apa yang diberikan (ciphertext, source code, binary, dsb)?
- Vulnerability / weakness apa yang dipakai?
- Kenapa pendekatan itu masuk akal?

Contoh:

```
File chall.py berisi:
    ct = bytes([c ^ 0x42 for c in flag])

Terlihat XOR dengan key tetap -> cukup XOR balik dengan 0x42.
```

## Solusi

Tunjukkan langkah / script yang dipakai. Sertakan command atau kode lengkap
supaya bisa direproduksi orang lain.

```python
ct = bytes.fromhex("2a212a2f323a")
key = 0x42
flag = bytes(c ^ key for c in ct)
print(flag)
```

Atau kalau pakai tools:

```bash
$ python3 solve.py
flag{contoh_flag_di_sini}
```

## Flag

```
flag{contoh_flag_di_sini}
```

## Catatan / Pembelajaran

- Hal yang dipelajari dari soal ini.
- Trick / teknik yang bisa dipakai di soal berikutnya.
