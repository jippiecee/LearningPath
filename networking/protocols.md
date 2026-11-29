Dokumen ini isinya catatan soal protokol-protokol yang kepake tiap kali kita akses sesuatu di internet.
Kalau catatan sebelumnya ngebahas perangkat fisik yang dilewatin data, ini ngebahas "bahasa" dan proses yang dipake data itu buat beneran nyampe dan diproses.

*301126*

**HOW A REQUEST ACTUALLY TRAVELS**

Jadi abis kita tau ada perangkat-perangkat yang dilewatin data (modem, router, switch, AP), 
sekarang kita bedah apa yang sebenarnya kejadian pas kita ketik `instagram.com` di address bar terus Enter.
Ternyata ada beberapa tahap yang jalan satu-satu sebelum akhirnya halaman itu muncul di layar kita.

**#1 DNS — nyari alamatnya dulu**

Device kita sebenarnya gatau instagram.com. yang dia tau itu cuman alamat ip, 
jadi dns ini ngubah instagram.com jadi alamat ip yang bisa dikenali device. DNS itu simpelnya kaya buku telpon versi alamat ip

Prosesnya estafet, nggak langsung ketemu:
1. Cache browser kita duluan yang dicek
2. Kalau nggak ada, cache OS
3. Kalau masih nggak ada, nanya ke **resolver** (biasanya punya ISP, atau yang kita pilih sendiri kayak 8.8.8.8 punya Google)

Begitu ketemu jawabannya, disimpen (cache) biar nggak perlu nanya ulang terus-terusan tiap kali kita buka situs yang sama.

*notes : pertanyaan DNS ini defaultnya dikirim polos, nggak dienkripsi, dan ini kejadian sebelum TLS aktif (ntar kita belajar apa itu tls). 
Jadi orang yang ada di jalur kita (misal yang megang wifi publik) bisa tau situs apa aja yang kita buka walaupun isinya HTTPS ( ntar kita juga belajar apa itu https).*

**#2 TCP Handshake**

Sebelum data beneran dikirim, client dan server harus buka koneksi dulu lewat **three-way handshake**:

1. **SYN** — client bilang "mau connect nih"
2. **SYN-ACK** — server jawab "oke bg gw terima, lu denger gw nggak?"
3. **ACK** — client jawab "iya denger" → koneksi resmi kebuka

Ini cuma kejadian di protokol **TCP**, bukan di semua protokol. TCP ini yang mastiin data nyampe lengkap dan berurutan (dipake buat HTTP/HTTPS, kirim file), 
beda sama **UDP** yang asal tembak tanpa basa-basi dulu, lebih cepet tapi nggak reliable (dipake buat video call, game online).

**#3 TLS Handshake**

TLS ini yang ngamanin data kita sebelum dikirim

Abis TCP kebuka, baru di atasnya ada proses TLS. Intinya TLS ngasih dua jaminan:
1. **Enkripsi** — data diacak biar yang nyadep di tengah jalan nggak bisa baca
2. **Autentikasi** — mastiin server yang kita ajak ngobrol beneran asli (lewat sertifikat digital), bukan orang lain yang nyamar

Setelah TLS kebentuk, baru semua data yang lewat (request, cookie, dll) dikirim dalam keadaan terenkripsi.

*notes : HTTPS itu bukan protokol baru, dia cuma HTTP + TLS doang. Makanya kalau buka situs pake HTTP polos (bukan HTTPS), 
kebanyakan server modern (Instagram, situs yang dideploy di Netlify, dll) bakal langsung nolak kasih konten dan cuma bales redirect ke versi HTTPS-nya.*

**#4 HTTP**

Setelah TCP dan TLS kelar, baru browser kirim **HTTP request** yang sebenarnya.

Tiap request punya **method**, nunjukin niatnya mau ngapain:
- **GET** — minta data (buka halaman, liat profil)
- **POST** — kirim data baru (submit form, upload foto, login)
- **PUT/PATCH** — update data yang udah ada
- **DELETE** — hapus data

Server balesnya pake **status code**, angka 3 digit:
- **200** — sukses
- **301/302** — redirect
- **403** — Forbidden, nggak punya hak akses
- **404** — nggak ketemu
- **500** — server error

Selain itu ada **header**, info tambahan yang nempel di request/response — isinya macem-macem, dari jenis data yang dikirim sampe cookie/token login.

nah jadi gitu gusy, jangan lupa ya, https itu sebenarnya cuman http yang pake protokol TLS

**Kesimpulannya, urutan lengkap dari ketik `instagram.com` sampe halaman muncul:**

DNS lookup → TCP handshake → TLS handshake → HTTP request → server proses → HTTP response → browser render halamannya.
