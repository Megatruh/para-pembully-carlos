# Writeup: OverTheWire Bandit Level 9 → Level 10

## Deskripsi

- **Kategori:** Linux Command
- **Soal:** Bandit Level 9 → Level 10
- **Server:** `bandit.labs.overthewire.org:2220`
- **Kesulitan:** Mudah

Password untuk level berikutnya tersimpan di `data.txt`, di antara beberapa
string yang bisa dibaca manusia. Password tersebut diawali oleh beberapa
karakter `=`.

## Analisis

Saya masuk ke server menggunakan akun `bandit9`, lalu memeriksa jenis file
`data.txt` dengan `file`. Hasilnya hanya menunjukkan `data`, jadi file ini
bukan file teks biasa yang bisa dibaca langsung.

Saya juga memeriksa jumlah baris dengan `wc -l`; hasilnya 71 baris. Jumlah ini
tidak terlalu besar, tetapi karena file mengandung data biner, membaca atau
memprosesnya sebagai teks biasa tidak selalu menghasilkan keluaran yang tepat.

Saat mencoba mencari karakter `=` dengan `grep`, perintah memberi tahu bahwa
masukannya terdeteksi sebagai file biner. Karena petunjuk soal menyebut ada
string yang bisa dibaca manusia di dalam file, `strings` menjadi pilihan yang
tepat: perintah ini menampilkan rangkaian karakter yang dapat dicetak dari
file biner.

## Solusi

Pertama, periksa file dan jumlah barisnya:

```bash
bandit9@bandit:~$ file data.txt
data.txt: data

bandit9@bandit:~$ wc -l data.txt
71 data.txt
```

Mencoba `grep` langsung tidak berhasil karena file dianggap biner:

```bash
bandit9@bandit:~$ cat data.txt | grep -E "="
grep: (standard input): binary file matches
```

Ekstrak string yang bisa dibaca, lalu cari baris yang berisi beberapa tanda
`=`:

```bash
bandit9@bandit:~$ strings data.txt | grep -E "=========="
}7;========== the
========== password
========== is				   
========== B0s2khmbT9u0geKuOoVG************
```

Di antara hasil tersebut, baris setelah `========== is` menunjukkan password
untuk level berikutnya.

## Password

```text
B0s2khmbT9u0geKuOoVG************
```

## Catatan / Pembelajaran

- `file` membantu mengenali jenis file, tetapi hasil `data` saja belum
  menjelaskan isi file secara rinci.
- `wc -l` menghitung karakter baris baru; angka tersebut bukan ukuran atau
  jaminan bahwa file aman dibaca sebagai teks.
- Gunakan `strings` untuk mengambil rangkaian teks yang dapat dicetak dari file
  biner, lalu kombinasikan dengan `grep` untuk mencari pola yang relevan.
