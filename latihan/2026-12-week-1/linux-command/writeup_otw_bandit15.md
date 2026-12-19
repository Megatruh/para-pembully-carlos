# Writeup: OverTheWire Bandit Level 15 → Level 16

## Deskripsi

- **Kategori:** SSL / TLS
- **Soal:** Bandit Level 15 → Level 16
- **Server:** `bandit.labs.overthewire.org:2220`
- **Kesulitan:** Mudah

Pada level ini, password untuk level berikutnya (`bandit16`) dapat diperoleh
dengan mengirimkan password level saat ini (`bandit15`) ke layanan SSL/TLS pada
port `30001` di `localhost`.

## Analisis

Koneksi SSL/TLS ke `localhost:30001` berhasil terhubung menggunakan protokol
`TLSv1.3` dengan *cipher* `TLS_AES_256_GCM_SHA384` dan *verify return code* `18`
(`self-signed certificate`). Setelah mengirimkan password level 15
(`pbLYuZtTg4MgaqfJx8jb************`), server merespons dengan `Correct!` dan
mengembalikan password level 16 (`kS0Hf0u5HiXFwKMKFqXv************`), lalu
menutup koneksi (`closed`).

## Solusi

### 1. Membuka koneksi SSL/TLS ke `localhost:30001`

Gunakan klien SSL/TLS (`openssl s_client`) untuk terhubung ke `localhost:30001`
hingga proses *handshake* selesai dan siap menerima input:

```text
Post-Handshake New Session Ticket arrived:
SSL-Session:
    Protocol  : TLSv1.3
    Cipher    : TLS_AES_256_GCM_SHA384
    Session-ID: AB0425BA38DA07ABF2B647B7102786CF8696D87A2D2B67D9952679057DC40207
    Session-ID-ctx: 
    Resumption PSK: FC496D7C5A3F2E9AE169B15F5628CA8E3E69918E6EF4AC90AE19B89A3E2E7AF66D2EC65FC32A2CB58DA24803848902C4
    PSK identity: None
    PSK identity hint: None
    SRP username: None
    TLS session ticket lifetime hint: 300 (seconds)
    TLS session ticket:
    0000 - f9 41 37 d9 12 92 b2 c8-98 a0 74 dc 5f 81 61 4f   .A7.......t._.aO
    0010 - 4b 0d a0 a9 c9 1a 87 49-a4 16 ce 0d 9a 3d 9d 94   K......I.....=..
    0020 - 8c 0e 88 98 5c c8 ed d3-5d 70 84 2e 60 30 85 38   ....\...]p..`0.8
    0030 - c7 2f 58 d0 3a 39 fb 89-ee ac d0 f1 fc af 0f 81   ./X.:9..........
    0040 - 4c ea 86 5c 72 f8 70 4f-94 ae 35 51 d4 95 5c ba   L..\r.pO..5Q..\.
    0050 - 3d 79 e6 47 e1 57 41 af-34 7d fd d0 f1 66 2c c1   =y.G.WA.4}...f,.
    0060 - a4 2d 54 2c dc a7 37 9f-5d 3b 0c e9 e1 14 79 25   .-T,..7.];....y%
    0070 - 5b 08 2a 93 89 e7 2d ff-fe 9f f3 b7 49 6d 21 fc   [.*...-.....Im!.
    0080 - 93 7a cb 26 c2 33 f9 03-39 69 e4 0f a9 67 10 4c   .z.&.3..9i...g.L
    0090 - 84 79 a1 55 04 23 81 1d-b5 4a 4c 5b 5f 55 09 3a   .y.U.#...JL[_U.:
    00a0 - a4 b1 62 68 0b b1 03 2e-80 64 61 d4 59 40 5e e2   ..bh.....da.Y@^.
    00b0 - c6 a4 78 ae a1 82 7d 71-16 e8 d4 4b 34 48 2f 0f   ..x...}q...K4H/.
    00c0 - 80 98 f9 47 d2 d5 ac 59-c4 0a fc 41 9e 14 a8 3a   ...G...Y...A...:
    00d0 - d5 fb 09 f7 1c 3a b5 98-76 5c 95 dd 5b 35 33 b2   .....:..v\..[53.

    Start Time: 1797430717
    Timeout   : 7200 (sec)
    Verify return code: 18 (self-signed certificate)
    Extended master secret: no
    Max Early Data: 0
---
read R BLOCK
```

### 2. Mengirimkan password dan menerima password level 16

Masukkan password level 15, lalu server membalas `Correct!` dan menampilkan
password level 16 sebelum menutup sesi:

```text
pbLYuZtTg4MgaqfJx8jb************
Correct!
kS0Hf0u5HiXFwKMKFqXv************

closed
```

## Password

```text
kS0Hf0u5HiXFwKMKFqXv************
```

## Catatan / Pembelajaran

- Koneksi ke port `30001` menggunakan protokol `TLSv1.3` dengan *cipher* `TLS_AES_256_GCM_SHA384` dan sertifikat *self-signed* (`Verify return code: 18 (self-signed certificate)`).
- Setelah mengirimkan password level 15, respons `Correct!` diikuti oleh password untuk level 16 dan status `closed`.
- Selalu sensor sebagian karakter password saat membagikan writeup sesuai aturan bermain OverTheWire.%                                          