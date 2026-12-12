# Writeup: Bandit Level 12 → Level 13 (Linux Command)

## Deskripsi

- **Kategori:** Linux Command
- **Soal:** OverTheWire Bandit Level 12 → Level 13
- **Server:** `ssh bandit12@bandit.labs.overthewire.org -p 2220`
- **Kesulitan:** Mudah

> Diberikan sebuah file `data.txt` di direktori *home* user `bandit12` yang berisi *hexdump* dari sebuah file yang telah dikompresi berulang kali. Tujuan tantangan ini adalah mengembalikan *hexdump* tersebut menjadi file biner asli dan mengekstrak seluruh lapisan kompresinya untuk mendapatkan password user `bandit13`.

## Analisis

Saat memeriksa direktori `/home/bandit12` menggunakan `ls -la`, terdapat file `data.txt` berukuran 2646 bytes dengan izin baca (`-rw-r-----`), sementara direktori *home* dimiliki oleh `root` sehingga tidak memiliki izin tulis (*write permission*). Melihat isinya dengan `xxd data.txt` memperlihatkan representasi teks *hexdump* yang diawali *magic bytes* `1f8b` (penanda format kompresi `gzip`).

Karena direktori aktif bersifat *read-only*, proses pengerjaan dipindahkan ke direktori sementara di `/tmp` menggunakan `mktemp -d`. Setelah `data.txt` disalin dan dikembalikan ke bentuk biner dengan `xxd -r`, dekompresi dilakukan secara bertahap dengan siklus:

1. Mengidentifikasi format asli file menggunakan perintah `file` (membaca *magic bytes*).
2. Menyesuaikan ekstensi file menggunakan `mv` agar dikenali oleh utilitas ekstraksi (`gunzip`, `bunzip2`, `tar`).
3. Mengekstrak file dan mengulangi proses hingga ditemukan file bertipe `ASCII text`.

## Solusi

### 1. Menyiapkan Direktori Kerja & Konversi Hexdump

Membuat direktori sementara di `/tmp`, menyalin `data.txt`, dan mengubah *hexdump* kembali menjadi file biner:

```bash
$ mktemp -d
/tmp/tmp.LromEjmD7L
$ cd /tmp/tmp.LromEjmD7L
$ cp ~/data.txt .
$ xxd -r data.txt > data
```

### 2. Dekompresi Lapisan 1 – 4

Mengecek tipe file biner hasil konversi dan mengekstraknya satu per satu:

```bash
# Lapisan 1: gzip
$ file data
data: gzip compressed data, was "data2.bin", last modified: Sun Oct 25 13:37:03 2026, max compression, from Unix, original size modulo 2^32 585
$ mv data data.gz
$ gunzip data.gz

# Lapisan 2: bzip2
$ file data
data: bzip2 compressed data, block size = 900k
$ mv data data.bz2
$ bunzip2 data.bz2

# Lapisan 3: gzip
$ file data
data: gzip compressed data, was "data4.bin", last modified: Sun Oct 25 13:37:03 2026, max compression, from Unix, original size modulo 2^32 20480
$ mv data data.gz
$ gunzip data.gz

# Lapisan 4: POSIX tar archive
$ file data
data: POSIX tar archive (GNU)
$ mv data data.tar
$ tar -xvf data.tar
data5.bin
```

### 3. Dekompresi Lapisan 5 – 8

Ekstraksi arsip `tar` menghasilkan file `data5.bin`. Siklus identifikasi dan ekstraksi dilanjutkan:

```bash
# Lapisan 5: POSIX tar archive
$ file data5.bin
data5.bin: POSIX tar archive (GNU)
$ mv data5.bin data5.tar
$ tar -xvf data5.tar
data6.bin

# Lapisan 6: bzip2
$ file data6.bin
data6.bin: bzip2 compressed data, block size = 900k
$ mv data6.bin data6.bz2
$ bunzip2 data6.bz2

# Lapisan 7: POSIX tar archive
$ file data6
data6: POSIX tar archive (GNU)
$ mv data6 data6.tar
$ tar -xvf data6.tar
data8.bin

# Lapisan 8: gzip
$ file data8.bin
data8.bin: gzip compressed data, was "data9.bin", last modified: Sun Oct 25 13:37:03 2026, max compression, from Unix, original size modulo 2^32 49
$ mv data8.bin data8.gz
$ gunzip data8.gz
```

### 4. Membaca Password

Memeriksa hasil ekstraksi akhir (`data8`) dan menampilkan isinya:

```bash
$ file data8
data8: ASCII text
$ cat data8
The password is qQYQiH0BPR8zR61qxYqX************
```

## Flag

```
qQYQiH0BPR8zR61qxYqX************
```

## Catatan / Pembelajaran

- **Konversi Hexdump (`xxd -r`):** Flag `-r` (*reverse*) pada `xxd` berfungsi membalikkan teks *hexdump* menjadi data biner mentah.
- **Identifikasi *Magic Bytes* (`file`):** Di Linux, tipe file tidak bergantung pada ekstensi nama file. Perintah `file` membaca *magic bytes* pada header file untuk menentukan format kompresi atau arsip yang sebenarnya.
- **Aturan Ekstensi Utilitas Kompresi:** Utilitas seperti `gunzip` dan `bunzip2` mewajibkan ekstensi standar (`.gz` dan `.bz2`) sebelum memproses file, sehingga perlu di-*rename* terlebih dahulu menggunakan `mv`.
- **Penggunaan `/tmp`:** Perintah `mktemp -d` aman digunakan untuk membuat ruang kerja sementara saat direktori aktif tidak memiliki izin tulis.
