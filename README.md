# para-pembully-carlos

Repo latihan CTF bersama.

## Struktur Repo

```
para-pembully-carlos/
├── common/                  # Referensi yang sering dipakai di semua latihan
│   ├── cheatsheets/         # Cheatsheet (pwn, crypto, web, dll)
│   └── scripts/             # Script bantu yang bisa dipakai ulang
└── latihan/                 # Tempat menaruh writeup soal latihan
    └── 2026-12-week-1/      # Tahun-bulan + nomor week latihan
        ├── <kategori-1>/    # Folder per kategori yang dipelajari minggu itu
        │   ├── writeup_<nama-soal>.md   # 1 file writeup = 1 soal
        │   └── ...
        └── <kategori-2>/
```

## Penjelasan

### `common/`

Berisi hal-hal yang sekiranya perlu dan akan sering ditemui saat latihan:

- **`cheatsheets/`** — ringkasan command, payload, dan teknik per kategori. Cek dulu sebelum mengerjakan soal.
- **`scripts/`** — script bantu yang bisa dipakai ulang (misalnya script exploit template, decoder, dsb).

### `latihan/`

Struktur folder latihan mengikuti format `YYYY-MM-week-N`:

- `YYYY-MM` = tahun dan bulan saat latihan dimulai.
- `week-N` = **nomor urut week latihan**, bukan berdasarkan tanggal kalender. Week ke-1 dihitung dari tanggal kita mulai latihan pertama kali.
- Setelah week itu selesai, kita buat folder week baru (`week-2`, dst) — tidak perlu menunggu ganti bulan.

Di dalam tiap folder week, ada satu folder untuk **tiap kategori** yang dipelajari di minggu tersebut (misalnya `pwn`, `web`, `crypto`, `reverse`, dll). Di dalam folder kategori, setiap soal yang dikerjakan punya satu file writeup dengan format:

```
writeup_<nama-soal>.md
```

Contoh: `latihan/2026-12-week-1/pwn/writeup_rop-quiz.md`
