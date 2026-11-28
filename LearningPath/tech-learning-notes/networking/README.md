# The Basics of Networking

> Catatan belajar mengenai konsep dasar jaringan komputer dan bagaimana perangkat berkomunikasi melalui jaringan.

**Last updated:** 2026-11-29

## Key Terms & Definitions

- **Network (Jaringan):** Sekumpulan dua atau lebih perangkat yang saling terhubung dan dapat berkomunikasi melalui media atau teknologi tertentu.
- **Internet:** Jaringan global yang menghubungkan berbagai jaringan komputer di seluruh dunia.
- **ISP (Internet Service Provider):** Perusahaan atau penyedia layanan yang memberikan akses internet kepada pengguna, contohnya Biznet dan IndiHome.
- **Device:** Perangkat elektronik yang dapat terhubung dan berkomunikasi dalam suatu jaringan, seperti laptop, ponsel, atau komputer.
- **Server:** Perangkat atau sistem yang menyediakan layanan atau sumber daya untuk diakses oleh client.
- **Client:** Perangkat atau aplikasi yang meminta layanan atau sumber daya dari server.
- **Request:** Pesan atau permintaan yang dikirim client kepada server untuk meminta data atau menjalankan suatu operasi.
- **Response:** Pesan balasan dari server terhadap request yang diterima.

> **Note:** Untuk sementara, definisi LAN, WAN, dan MAN tidak dibahas di sini karena konsep tersebut sudah pernah dipelajari sebelumnya. Bagian ini bisa dilengkapi kembali jika diperlukan.

## 1. How Do We Communicate Online?

Pernah nggak kalian membayangkan bagaimana kita bisa mengakses Instagram? Atau bagaimana kita bisa scroll TikTok berjam-jam? Apakah karena perangkat kita terhubung secara langsung satu sama lain? Tidak sesederhana itu.

Setiap kali membuka Instagram, TikTok, YouTube, atau aplikasi online lainnya, perangkat kita melakukan pertukaran data dengan server melalui jaringan.

Misalnya, ketika membuka profil seseorang di Instagram:

1. Aplikasi di perangkat kita bertindak sebagai **client**.
2. Client mengirim **request** melalui jaringan menuju server Instagram.
3. Server memproses request tersebut.
4. Server mengirimkan **response** berisi data yang diminta.
5. Aplikasi menerima dan menampilkan data profil tersebut.

Proses pengiriman request dan penerimaan response ini dikenal sebagai **request-response cycle**.

Proses tersebut terjadi berulang kali ketika kita berinteraksi dengan aplikasi online—misalnya saat membuka profil, melihat foto, membaca komentar, atau melakukan refresh halaman.

Jadi, pertukaran data bukan hanya terjadi ketika kita mengunggah foto, mengirim pesan, atau mengunggah video. Saat mengambil dan menampilkan informasi dari layanan online pun perangkat kita melakukan komunikasi jaringan.

### Gambaran sederhana

```text
[Client / Device]
       |
       | Request
       v
[Network / Internet]
       |
       v
[Application Server]
       |
       | Response
       v
[Network / Internet]
       |
       v
[Client displays the data]
```

Pertukaran data ini tidak terjadi secara ajaib atau selalu secara langsung. Agar data dapat berpindah dari client menuju server yang dituju, ada proses komunikasi dan sejumlah komponen jaringan yang bekerja bersama.

**Pertanyaan lanjutan:**
- Bagaimana perangkat mengetahui alamat server tujuan?
- Apa peran IP address dan DNS?
- Bagaimana data dikirim melalui router?
- Apa perbedaan TCP dan UDP?
- Bagaimana HTTP dan HTTPS bekerja?

## 2. Networking Devices

TODO: Tambahkan pembahasan modem, router, switch, access point, firewall, dan perangkat jaringan lainnya.

## 3. Protocols & Addressing

TODO: Tambahkan IP address, MAC address, DNS, DHCP, TCP, UDP, HTTP, dan HTTPS.

## References & Further Learning

TODO: Tambahkan tautan dokumentasi atau sumber belajar yang digunakan.
