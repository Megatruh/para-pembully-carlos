# Writeup: OverTheWire Bandit Level 19 → Level 20

## Deskripsi

- **Kategori:** Linux Command
- **Soal:** Bandit Level 19 → Level 20
- **Server:** `bandit.labs.overthewire.org:2220` (user `bandit19`)
- **Kesulitan:** Mudah

Pada level ini, terdapat sebuah binary *setuid* di home directory
(`bandit20-do`). Tujuannya adalah menggunakan binary tersebut untuk membaca
password level 20 di `/etc/bandit_pass/bandit20`.

## Analisis

Tujuan level ini adalah mengeksploitasi binary yang memiliki permission
*setuid*. Binary `bandit20-do` adalah program yang berjalan sebagai user
`bandit20` berkat bit *setuid*, sehingga bisa dipakai untuk mengeksekusi
perintah sebagai user `bandit20`.

Langkah pertama, jalankan binary tanpa argumen untuk melihat cara pakainya:

```text
bandit19@bandit:~$ ./bandit20-do
Run a command as another user.
  Example: ./bandit20-do whoami
```

Program ini menerima perintah sebagai argumen dan menjalankannya sebagai user
lain. Cek dengan `whoami`:

```text
bandit19@bandit:~$ ./bandit20-do whoami
bandit20
```

Perintah `whoami` dijalankan sebagai `bandit20`, membuktikan binary ini
memiliki *effective user ID* (EUID) milik `bandit20`.

Verifikasi permission file dengan `ls -l`:

```text
bandit19@bandit:~$ ls -la
-rwsr-x---   1 bandit20 bandit19 14880 Oct 25 13:37 bandit20-do
```

Output `ls -la` menunjukkan permission `-rwsr-x---` dengan kepemilikan
`bandit20:bandit19`. Huruf `s` (huruf kecil) pada bagian owner menandakan
bit *setuid* aktif bersamaan dengan izin eksekusi (`x`). Akibatnya, ketika
user `bandit19` mengeksekusi binary ini (yang diizinkan melalui permission
grup `r-x`), proses berjalan dengan *Effective User ID* (EUID) milik
`bandit20`. Karena itu, binary ini bisa dipakai untuk membaca file password
yang hanya bisa diakses oleh `bandit20`, yaitu
`/etc/bandit_pass/bandit20`.

## Solusi

Setelah memahami cara kerja binary, tinggal gunakan `bandit20-do` untuk
menjalankan `cat` terhadap file password `bandit20`:

```text
bandit19@bandit:~$ ./bandit20-do cat /etc/bandit_pass/bandit20
4pIjcunZ0fK2vmp3IwfG************
```

Password yang didapatkan kemudian bisa dipakai untuk login sebagai
`bandit20` dan melanjutkan ke level berikutnya.

## Password

```text
4pIjcunZ0fK2vmp3IwfG************
```

## Catatan / Pembelajaran

- Binary *setuid* mengeksekusi program dengan EUID milik pemilik file,
  bukan pemilik proses yang menjalankannya — konsep ini sering dipakai
  untuk eskalasi privilege di level bandit.
- Selalu sensor sebagian karakter password saat membagikan writeup sesuai
  aturan bermain OverTheWire.

Pembelajaran yang bisa diambil dari tantangan ini:

1. **Membaca & menganalisis izin file (`rwsr-x---`)**
   - Paham bagaimana membaca kombinasi owner, group, dan special
     permission (`s`).
   - Bisa membedakan bahwa meskipun akun bukan pemilik file
     (`bandit20`), posisi akun sebagai anggota grup (`bandit19`) sudah
     cukup menjadi pintu masuk untuk mengeksekusi file tersebut.

2. **Memahami konsep Effective User ID (EUID) lewat setuid**
   - Melihat bukti nyata bahwa identitas yang menjalankan perintah bisa
     berubah di tengah jalan: akun login tetap `bandit19`, tetapi proses
     yang lahir dari binary setuid berjalan dengan hak akses `bandit20`.

3. **Pola kerja wrapper binary & command execution**
   - Memahami bahwa sebuah program bisa menerima perintah lain sebagai
     argumen (`./bandit20-do <perintah>`) dan mewariskan hak aksesnya ke
     proses anak (*child process*) yang ia jalankan — prinsip dasar di
     balik utilitas seperti `sudo`.

4. **Dasar privilege escalation di dunia nyata (audit keamanan)**
   - Dalam skenario pentesting atau CTF nyata, salah satu langkah
     enumerasi pertama setelah masuk ke mesin target adalah mencari file
     setuid (misalnya lewat `find / -perm -4000 2>/dev/null`).
   - Jika administrator salah memberi bit setuid pada binary kustom atau
     program standar (seperti daftar di GTFOBins), penyerang bisa naik
     hak akses hingga menjadi root.
