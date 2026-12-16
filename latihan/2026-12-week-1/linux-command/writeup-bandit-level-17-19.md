# Writeup: Bandit Level 17 → 19 (OverTheWire)

## Deskripsi

* **Kategori:** Linux Wargame / Command Line & SSH
* **Soal:** Bandit Level 17 → Level 18 & Level 18 → Level 19
* **Server:** `ssh bandit17@bandit.labs.overthewire.org -p 2220`
* **Kesulitan:** Mudah – Menengah

### Level 17 → Level 18

> There are 2 files in the homedirectory: `passwords.old` and `passwords.new`. The password for the next level is in `passwords.new` and is the only line that has been changed between `passwords.old` and `passwords.new`.
>
> **NOTE:** if you have solved this level and see `'Byebye!'` when trying to log into `bandit18`, this is related to the next level, `bandit19`.
>
> **Commands you may need to solve this level:** `cat`, `grep`, `ls`, `diff`

### Level 18 → Level 19

> The password for the next level is stored in a file `readme` in the homedirectory. Unfortunately, someone has modified `.bashrc` to log you out when you log in with SSH.
>
> **Commands you may need to solve this level:** `ssh`, `ls`, `cat`

---

## Analisis

### 1. Perbandingan File (`bandit17` → `bandit18`)

Di dalam direktori home `bandit17` terdapat dua file berukuran identik (`3300` bytes), yaitu `passwords.old` dan `passwords.new`. Karena hanya satu baris yang berubah, perintah `diff` dapat langsung mengisolasi baris perbedaannya secara presisi tanpa perlu memeriksa ratusan baris secara manual.

### 2. Jebakan `.bashrc` dan Mode SSH Non-Interaktif (`bandit18` → `bandit19`)

Saat mencoba login interaktif normal ke `bandit18`, autentikasi sebenarnya berhasil, tetapi koneksi langsung terputus setelah menampilkan pesan `Byebye!`:

* Investigasi menggunakan mode debug (`ssh -vvv`) menunjukkan bahwa sesi ditutup dengan `exit-status 0` (keluar secara normal oleh perintah program, bukan karena error koneksi).
* Pada sistem Linux berbasis Debian dengan shell default `/bin/bash`, setiap sesi *interactive login* akan mengeksekusi `~/.bashrc` sebelum menampilkan prompt. Di akun `bandit18`, bagian akhir `.bashrc` disisipi:

  ```bash
  echo 'Byebye !'
  exit 0
  ```
* Karena izin file `.bashrc` adalah `-rw-r-----` dengan pemilik `bandit19:bandit18`, akun `bandit18` hanya memiliki akses baca (*read-only*) dan tidak dapat menghapus maupun memodifikasinya.
* **Solusi bypass:** Mengirimkan perintah langsung sebagai argumen di ujung perintah `ssh` memaksa server menjalankan **sesi non-interaktif** (*single command execution*). Dalam mode ini, `bash` tidak dimuat sebagai shell interaktif sehingga `~/.bashrc` dilewati sepenuhnya dan perintah langsung dieksekusi.

---

## Solusi

### Langkah 1: Mencari Password `bandit18` dengan `diff`

Mengecek isi direktori home `bandit17` dan membandingkan `passwords.old` dengan `passwords.new`:

```bash
bandit17@bandit:~$ ls -la
total 36
drwxr-xr-x   3 root     root     4096 Oct 25 13:37 .
drwxr-xr-x 150 root     root     4096 Oct 25 13:40 ..
-rw-r-----   1 bandit17 bandit17   33 Oct 25 13:37 .bandit16.password
-rw-r--r--   1 root     root      220 Feb 13  2026 .bash_logout
-rw-r--r--   1 root     root     3851 Oct 25 13:21 .bashrc
-rw-r--r--   1 root     root      807 Feb 13  2026 .profile
drwxr-xr-x   2 root     root     4096 Oct 25 13:37 .ssh
-rw-r-----   1 bandit18 bandit17 3300 Oct 25 13:37 passwords.new
-rw-r-----   1 bandit18 bandit17 3300 Oct 25 13:37 passwords.old

bandit17@bandit:~$ diff passwords.old passwords.new 
42c42
< 1WJHmb0k7TH4piWp9Pd0************
---
> OQxXZjELndr90zuhOTDY************
```

Baris ke-42 pada `passwords.new` (`>`) adalah password untuk `bandit18`.

### Langkah 2: Bypass `.bashrc` via Non-Interactive SSH Command

Menjalankan perintah `ls -la` langsung melalui argumen SSH tanpa menunggu terminal interaktif untuk memastikan daftar file di home `bandit18`:

```bash
┌─shatramaja@debian in ~/Projects/overthewire 
└─❯ ssh bandit18@bandit.labs.overthewire.org -p 2220 "ls -la"
                         _                     _ _ _   
                        | |__   __ _ _ __   __| (_) |_ 
                        | '_ \ / _` | '_ \ / _` | | __|
                        | |_) | (_| | | | | (_| | | |_ 
                        |_.__/ \__,_|_| |_|\__,_|_|\__|
                                                     

                      This is an OverTheWire game server. 
            More information on http://www.overthewire.org/wargames

backend: gibson-1
bandit18@bandit.labs.overthewire.org's password: 
total 24
drwxr-xr-x   2 root     root     4096 Oct 25 13:37 .
drwxr-xr-x 150 root     root     4096 Oct 25 13:40 ..
-rw-r--r--   1 root     root      220 Feb 13  2026 .bash_logout
-rw-r-----   1 bandit19 bandit18 3874 Oct 25 13:37 .bashrc
-rw-r--r--   1 root     root      807 Feb 13  2026 .profile
-rw-r-----   1 bandit19 bandit18   33 Oct 25 13:37 readme
```

### Langkah 3: Membaca File `readme` untuk Password `bandit19`

Menggunakan teknik eksekusi remote yang sama untuk langsung membaca isi file `readme` (atau alternatif `ssh -t bandit18@... "bash --norc"` jika membutuhkan sesi shell interaktif tanpa memuat `.bashrc`):

```bash
ssh bandit18@bandit.labs.overthewire.org -p 2220 "cat readme"
```

---

## Flag / Password

* **Password `bandit18`:**

  ```text
  OQxXZjELndr90zuhOTDYB************
  ```
* **Password `bandit19`:** *(Diperoleh dari output `cat readme` pada akun `bandit18`)*

---

## Catatan / Pembelajaran

* **Perbedaan Sesi SSH Interaktif vs Non-Interaktif:** Sesi SSH tanpa argumen perintah akan memuat shell interaktif dan menjalankan file inisialisasi seperti `~/.bashrc` atau `~/.zshrc`. Menempelkan perintah di akhir command `ssh` melewati file konfigurasi shell tersebut dan mengeksekusi perintah secara langsung.
* **Alternatif Bypass Shell Startup:** Jika tetap membutuhkan sesi interaktif yang bersih tanpa menjalankan file konfigurasi user, gunakan alokasi pseudo-terminal (`-t`) dengan flag anti-rc milik shell terkait, seperti `bash --norc` atau `zsh -f`.
* **Diagnostik Koneksi SSH:** Flag `-vvv` pada `ssh` sangat berguna untuk membedakan antara kegagalan autentikasi, masalah jaringan, atau terminasi sesi yang disengaja oleh server (`exit-status 0`).
