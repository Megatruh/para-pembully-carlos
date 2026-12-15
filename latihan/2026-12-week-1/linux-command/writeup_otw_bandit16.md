# Writeup: OverTheWire Bandit Level 16 → Level 17

## Deskripsi

- **Kategori:** Linux Command
- **Soal:** Bandit Level 16 → Level 17
- **Server:** `bandit.labs.overthewire.org:2220`
- **Kesulitan:** Sedang

Kredensial untuk level berikutnya dapat diperoleh dengan mengirimkan password
level saat ini ke sebuah port di `localhost` pada rentang 31000–32000. Langkah
pertama adalah menemukan port mana saja yang sedang listen, lalu menentukan
mana yang berbicara SSL/TLS dan mana yang tidak. Hanya satu server yang akan
memberikan kredensial level berikutnya; server lainnya hanya mengembalikan
apa pun yang kita kirimkan.

Perintah yang mungkin diperlukan antara lain `ssh`, `telnet`, `nc`, `ncat`,
`socat`, `openssl`, `openssl s_client`, `nmap`, `netstat`, dan `ss`.

## Analisis

Karena target berada di `localhost` dan kita sudah punya akses SSH sebagai
`bandit16`, semua pengecekan port dilakukan dari dalam sesi SSH tersebut.

Strategi penyelesaiannya:

1. **Port scanning** — Gunakan `nmap` dengan flag `-sV` untuk melakukan service
   detection sekaligus mengidentifikasi port yang memakai SSL/TLS. Flag `-sV`
   membuat nmap mengirim probe dan menganalisis banner/jawaban service, sehingga
   port SSL sering terdeteksi sebagai `ssl/echo` atau service `ssl/*`.
2. **Identifikasi kandidat SSL** — Dari hasil scan, ada beberapa port `echo`
   (plain TCP) dan dua port berawalan `ssl/`. Port `echo` biasa kemungkinan
   besar hanyalah echo server sesuai deskripsi soal.
3. **Tes koneksi TLS** — Gunakan `openssl s_client -connect 127.0.0.1:<port>`
   untuk menyambungkan ke port kandidat dan mengirim password level 16.
4. **Kendala `KEYUPDATE`** — Password level 16 kebetulan diawali huruf `k`/`K`.
   Di `openssl s_client`, baris input yang diawali `k` atau `K` diinterpretasikan
   sebagai perintah kontrol TLS 1.3 *KeyUpdate*, bukan data yang dikirim ke
   server. Solusinya adalah menambahkan flag `-quiet` agar mode interaktif
   dinonaktifkan dan input diteruskan apa adanya ke server.
5. **Membedakan server asli** — Port SSL pertama (`31518`) hanya meng-echo
   kembali input, sesuai deskripsi "the others will simply send back to you
   whatever you send to it". Port SSL kedua (`31790`) merespons `Correct!`
   dan mengirim private key SSH untuk user `bandit17`.

## Solusi

### 1. Port scanning dengan nmap

Setelah login sebagai `bandit16`, scan rentang port yang disebutkan soal:

```bash
bandit16@bandit:~$ nmap -sV -p 31000-32000 127.0.0.1
```

Hasil yang relevan:

```text
PORT      STATE SERVICE     VERSION
31046/tcp open  echo
31518/tcp open  ssl/echo
31691/tcp open  echo
31790/tcp open  ssl/unknown
31960/tcp open  echo
```

Terlihat ada dua port yang terindikasi SSL: `31518` dan `31790`.

### 2. Mencoba port SSL pertama — `31518`

```bash
bandit16@bandit:~$ openssl s_client -connect 127.0.0.1:31518
```

Setelah mengirim password level 16, output menunjukkan password di-echo
dikembalikan dan diikuti pesan `KEYUPDATE`. Ternyata password diawali huruf
`k`, yang di `s_client` berfungsi sebagai shortcut perintah TLS 1.3
*KeyUpdate* — bukan data yang dikirim ke server.

Solusinya: tambahkan flag `-quiet` agar perintah interaktif (`k`, `q`, `R`)
dinonaktifkan:

```bash
bandit16@bandit:~$ openssl s_client -connect 127.0.0.1:31518 -quiet
```

Namun port ini tetap hanya meng-echo input kembali — ini bukan server yang
benar.

### 3. Mencoba port SSL kedua — `31790`

```bash
bandit16@bandit:~$ openssl s_client -connect 127.0.0.1:31790 -quiet
```

Setelah memasukkan password level 16, server merespons `Correct!` dan
mengirimkan private key SSH:

```text
depth=0 CN=SnakeOil
verify error:num=18:self-signed certificate
...
kS0Hf0u5HiXFwKMKFqXv************
Correct!
-----BEGIN OPENSSH PRIVATE KEY-----
b3BlbnNzaC1rZXktdjEAAAAABG5vbmUAAAAEbm9uZQAAAAAAAAABAAABlwAAAAdzc2gtcn
NhAAAAAwEAAQAAAYEAvdSaw8j1FQ2DjtbQPGiEVtqEG5kt3g71uDlixg42vRN2MvWRVnGQ
t4k9T9tDWaisnn+6I4RCkhEzw231WA6KVc0Sd0+6/6Cp1Egp4o4l+xf5gPNo7A2OqjqN67
Hhy6I71GBjyUBnp6vEtkI3WZmZtuxpCMPyHSy7m56lipJFddKEOUCX21hNWWy2SAZQFBub
...
rJ5/uiOEQpIRM8Nt9VgOilXNEndPuv+gqdRIKeKOJfsX+YDzaOwNjqo6jeux4cuiO9RgY8
...
AQIDBA==
-----END OPENSSH PRIVATE KEY-----
```

*(Isi private key dipotong — hanya baris awal dan akhir ditampilkan.)*

### 4. Menyimpan key dan login sebagai `bandit17`

Private key disalin ke mesin lokal, permission-nya diperketat, lalu dipakai
untuk SSH:

```bash
$ nano sshkey-bandit17.key
$ chmod 600 sshkey-bandit17.key
$ ssh -i sshkey-bandit17.key bandit17@bandit.labs.overthewire.org -p 2220
```

Setelah masuk, password level 17 dibaca dari direktori yang sama seperti level-level sebelumnya yaitu di directory /etc/bandit_pass/ . password hanya bisa dibaca oleh pengguna di level tersebut. Karena kita butuh password level 17 dan kita sedang punya akses di level 17 maka dijalankanlah perintah pembacaan.

```bash
bandit17@bandit:~$ cat /etc/bandit_pass/bandit17
pWXMAZoxGC8JmDMfmT5M************
```

Dilakukan verifikasi dengan cara melakukan remote ssh ke level 17 menggunakan password yang baru diperoleh

```Shell
┌─shatramaja@debian in ~/Projects/overthewire 
└─❯ ssh bandit17@bandit.labs.overthewire.org -p 2220                    
                         _                     _ _ _   
                        | |__   __ _ _ __   __| (_) |_ 
                        | '_ \ / _` | '_ \ / _` | | __|
                        | |_) | (_| | | | | (_| | | |_ 
                        |_.__/ \__,_|_| |_|\__,_|_|\__|
                                                     

                      This is an OverTheWire game server. 
            More information on http://www.overthewire.org/wargames

backend: gibson-0
bandit17@bandit.labs.overthewire.org's password: 

      ,----..            ,----,          .---.
     /   /   \         ,/   .`|         /. ./|
    /   .     :      ,`   .'  :     .--'.  ' ;
   .   /   ;.  \   ;    ;     /    /__./ \ : |
  .   ;   /  ` ; .'___,/    ,' .--'.  '   \' .
  ;   |  ; \ ; | |    :     | /___/ \ |    ' '
  |   :  | ; | ' ;    |.';  ; ;   \  \;      :
  .   |  ' ' ' : `----'  |  |  \   ;  `      |
  '   ;  \; /  |     '   :  ;   .   \    .\  ;
   \   \  ',  /      |   |  '    \   \   ' \ |
    ;   :    /       '   :  |     :   '  |--"
     \   \ .'        ;   |.'       \   \ ;
  www. `---` ver     '---' he       '---" ire.org


Welcome to OverTheWire!
...
--[ More information ]--

  For more information regarding individual wargames, visit
  http://www.overthewire.org/wargames/

  For support, questions or comments, contact us on discord or IRC.

  Enjoy your stay!

bandit17@bandit:~$ 
```

Verifikasi dengan login biasa sebagai `bandit17` menggunakan password tersebut
berhasil.

## Flag

```text
pWXMAZoxGC8JmDMfmT5M************
```

## Catatan / Pembelajaran

- `nmap -sV` sangat membantu membedakan port `echo` biasa dan port SSL tanpa
  harus mengetes satu per satu secara manual.
- Di `openssl s_client`, huruf `k`/`K` di awal baris input adalah shortcut
  perintah TLS 1.3 *KeyUpdate*; gunakan flag `-quiet` agar input dikirim
  mentah ke server. Ini jebakan umum kalau password/data yang dikirim
  kebetulan diawali `k`/`K`.
- Server echo dan server asli bisa dibedakan dari respons: echo server
  mengembalikan input apa adanya, sedangkan server level mengembalikan
  `Correct!` beserta kredensial.
- Pola OverTheWire konsisten: password tiap level tersimpan di
  `/etc/bandit_pass/bandit<N>` dan hanya bisa dibaca user level tersebut.
- Private key SSH jangan pernah dibagikan atau ditulis utuh di write-up;
  cukup simpan salinannya secara aman di lokal.
