# Writeup: OverTheWire Bandit Level 13 → Level 14

## Deskripsi

- **Kategori:** Linux Command
- **Soal:** Bandit Level 13 → Level 14
- **Server:** `bandit.labs.overthewire.org:2220`
- **Kesulitan:** Mudah

Untuk level ini, tujuannya bukan mendapatkan password level berikutnya.
Sebaliknya, di direktori *home* user `bandit13` tersedia private SSH key yang
harus digunakan untuk login sebagai user `bandit14`. Password level berikutnya
tersimpan di `/etc/bandit_pass/bandit14` dan hanya dapat dibaca oleh user
`bandit14`. File hint di direktori *home* juga dapat membantu, dan perintah
yang mungkin diperlukan antara lain `ssh`, `scp`, `umask`, `chmod`, `cat`,
`nc`, dan `install`.

## Analisis

Setelah memeriksa direktori *home* `bandit13`, saya menemukan file
`sshkey.private`. Saya mencoba memakainya untuk SSH ke `bandit14` langsung dari
sesi Bandit yang sedang berjalan. Login tidak berhasil karena server membatasi
koneksi SSH yang berasal dari `localhost` untuk menghemat sumber daya.

Pesan tersebut bukan berarti private key salah. Solusinya adalah keluar dari
sesi `bandit13`, menyalin key ke file di mesin lokal, lalu menjalankan SSH dari
terminal lokal. Isi private key tidak dicantumkan dalam write-up ini.

## Solusi

### 1. Memeriksa file key di akun `bandit13`

```bash
bandit13@bandit:~$ ls
HINT  sshkey.private
```

Percobaan login langsung dari sesi Bandit ditolak karena koneksi berasal dari
`localhost`:

```text
!!! You are trying to log into this SSH server from localhost.
!!! Connecting from/to localhost is blocked to conserve resources.
!!! Please log out and log in again, directly from your client machine.
```

Saya keluar dari sesi `bandit13` dan menyalin isi `sshkey.private` ke file
lokal bernama `sshkey-bandit14.key`. Pastikan private key tidak dibagikan atau
dimasukkan ke write-up.

### 2. Login ke `bandit14` dari mesin lokal

Di terminal lokal, atur izin file key agar hanya pemiliknya yang dapat
membacanya, kemudian gunakan key untuk login:

```bash
$ chmod 600 sshkey-bandit14.key
$ ssh -i sshkey-bandit14.key bandit14@bandit.labs.overthewire.org -p 2220
```

Setelah berhasil masuk, baca password yang tersedia untuk level berikutnya:

```bash
bandit14@bandit:~$ cat /etc/bandit_pass/bandit14
aaWecNkG4FhxJQxz07ui************
```

## Password

```text
aaWecNkG4FhxJQxz07ui************
```

## Catatan / Pembelajaran

- Pesan `localhost` menunjukkan pembatasan koneksi dari server, bukan
  kesalahan autentikasi key. Jalankan koneksi dari mesin klien setelah keluar
  dari sesi Bandit.
- Opsi `ssh -i` menentukan private key yang digunakan untuk autentikasi.
- Gunakan `chmod 600` untuk membatasi akses file private key kepada pemiliknya.
- Jangan menampilkan atau mengunggah isi private key karena siapa pun yang
  memilikinya dapat mencoba menggunakannya untuk autentikasi.
