# Writeup: OverTheWire Bandit Level 20 → Level 21 (Linux Command)

## Deskripsi

- **Kategori:** Linux Command
- **Soal:** OverTheWire Bandit Level 20 → Level 21
- **Server:** `bandit.labs.overthewire.org:2220` (user `bandit20`)
- **Kesulitan:** Menengah

> Di home directory terdapat binary *setuid* yang terhubung ke port TCP localhost yang ditentukan. Binary membaca satu baris dari koneksi tersebut dan membandingkannya dengan password `bandit20`. Jika cocok, binary mengirimkan password untuk level berikutnya.

## Analisis

Binary `suconnect` dimiliki oleh `bandit21` dan memiliki bit *setuid* aktif (`-rwsr-x---`). Dengan demikian, binary dapat melakukan koneksi TCP ke port yang diberikan sebagai argumen dan mengirimkan password level berikutnya setelah menerima password `bandit20` yang benar.

Pendekatan yang digunakan adalah menyiapkan listener `nc` pada port `5432` di localhost, dengan input dari file password `bandit20`. Setelah listener siap, `suconnect` diarahkan ke port tersebut. `tmux` menjaga listener tetap berjalan saat perintah `suconnect` dijalankan dari terminal luar sesi.

## Solusi

Pertama, periksa isi direktori dan jalankan binary tanpa argumen untuk melihat penggunaan serta cara kerjanya:

```text
bandit20@bandit:~$ ls -la
total 36
drwxr-xr-x   2 root     root      4096 Oct 25 13:37 .
drwxr-xr-x 150 root     root      4096 Oct 25 13:40 ..
-rw-r--r--   1 root     root       220 Feb 13  2026 .bash_logout
-rw-r--r--   1 root     root      3851 Oct 25 13:21 .bashrc
-rw-r--r--   1 root     root       807 Feb 13  2026 .profile
-rwsr-x---   1 bandit21 bandit20 15604 Oct 25 13:37 suconnect
bandit20@bandit:~$ ./suconnect
Usage: ./suconnect <portnumber>
This program will connect to the given port on localhost using TCP. If it receives the correct password from the other side, the next password is transmitted back.
```

Selanjutnya, buat sesi `tmux` baru bernama `bandit20` dengan `tmux new -s bandit20`. Setelah masuk ke sesi tersebut, jalankan listener pada port `5432` dengan input dari file password level saat ini. Setelah listener berjalan, detach dari `tmux` menggunakan `Ctrl+b`, kemudian `d`:

```text
bandit20@bandit:~$ tmux new -s bandit20
bandit20@bandit:~$ nc -l -v -p 5432 < /etc/bandit_pass/bandit20
Listening on 0.0.0.0 5432
# Detach dari tmux menggunakan Ctrl+b kemudian d
```

Pada perintah `nc`, opsi `-l` menjalankan mode *listen* untuk menunggu koneksi masuk, `-v` menampilkan informasi koneksi secara lebih rinci, dan `-p 5432` menentukan port lokal yang digunakan listener.

Di terminal luar sesi `tmux`, jalankan `suconnect` dengan port yang sama:

```text
bandit20@bandit:~$ ./suconnect 5432
Read: 4pIjcunZ0fK2vmp3IwfG************
Password matches, sending next password
bandit20@bandit:~$
```

Untuk masuk kembali ke sesi `tmux` yang tadi di-detach, jalankan `tmux attach -t bandit20`:

```text
bandit20@bandit:~$ tmux attach -t bandit20
```

Setelah kembali ke sesi tersebut, lihat koneksi masuk dan password level berikutnya yang dikirimkan:

```text
bandit20@bandit:~$ nc -l -v -p 5432 < /etc/bandit_pass/bandit20
Listening on 0.0.0.0 5432
Connection received on localhost 59522
bW9kBv5WC3P4yoDyf12L************
bandit20@bandit:~$
```

## Flag

```text
Password bandit20: 4pIjcunZ0fK2vmp3IwfG************
Password bandit21: bW9kBv5WC3P4yoDyf12L************
```

## Catatan / Pembelajaran

- Bit *setuid* membuat program berjalan dengan hak akses pemilik file; pada kasus ini, `suconnect` dimiliki oleh `bandit21`.
- Listener TCP dapat menerima koneksi lokal pada port tertentu. Di tantangan ini, `suconnect` bertindak sebagai klien yang memeriksa input dari listener.
- `tmux` memungkinkan sebuah proses tetap berjalan ketika berpindah ke terminal lain.
- Sensor password atau flag sebelum membagikan writeup, termasuk nilainya yang muncul di output terminal.
