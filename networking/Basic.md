Dokumen ini dibuat sebagai tempat untuk mencatat, memahami, dan mendalami berbagai konsep yang aku pelajari. Tidak hanya berisi teori, tetapi juga penjelasan menggunakan pemahamanku sendiri, contoh penerapan, analisis kasus, serta hal-hal yang masih ingin aku cari tahu lebih lanjut kedepanya.

Melalui dokumentasi ini, aku berharap dapat membangun pemahaman yang lebih kuat, memperluas wawasan, dan melihat perkembangan proses belajarku dari waktu ke waktu.

Bagi yang membaca dokumentasi ini, kalian di bebaskan untuk belajar, mengkritik, dan menganalisis segala hal yang aku tulis disini. Semoga bisa berguna bagi aku sendiri dan kalian semua `^.^`


*291126*

**THE BASIC OF NETWORKING**

*Key terms & Definitions* :

(+) Jaringan : sekumpulan dua atau lebih perangkat yang saling terhubung dan berkomunikasi melalui media tertentu

(+) internet : Jaringan global yang menghubungkan seluruh jaringan komputer di seluruh dunia
 
(+) ISP : adalah perusahaan atau penyedia layanan yang menyediakan akses koneksi internet kepada pengguna, contohnya Biznet, Indihome dll

(+) Device : Alat elektronik yg dapat berhubung dan berkominkasi dalam suatu jaringan, seperti laptop, hp, atau computer

(+) Server : Perangkat atau sistem yang menyediakan layanan atau media yang bisa di akses oleh Client

(+) Client : Perangkat yang memintan layanan atau sumber daya dari server

(+) Request : Aktivitas yang dilakukan client ketika meminta data, atau memberi perintah ke server

(+) Response : Jawaban langsung dari server

*Note : aku disini males ngejelasin definisi dari LAN, WAN, MAN, karna aku yakin kalian juga udah belajar dari SMP* 


#1 How do we communicate online, or simply how does a network Works?

Pernah ga kalian ngebayangin gimana kita bisa akses instagram? atau gimana kita bisa GENUINELY scroll tiktok berjam jam. Apakah karna kita bisa saling terhubung online secara langsung? Engga ya..

setiap kalian buka ig, tiktok, atau bahkan youtube, kalian sebenarnya selalu ngirim data. kita ( client ) bisa sebut aktivitas itu sebagai request. 

contohnya ketika lu lagi ngestalk ig orang yang lu suka, lu sebenarnya ngirim request ke server ( instagram ) lewat internet untuk mendapatkan profile dia yang nantinya server, bakal balik ngirim data profile orang itu. Datanya bakal lu terima dan akan tampil di aplikasi device lu. Proses itu terjadi terus menerus.

Proses pengiriman request dan penerimaan response ini disebut **Request-Response Cycle**.

Proses ini terjadi berulang kali setiap kali kita berinteraksi dengan aplikasi online. Misalnya, ketika membuka profil seseorang, melihat foto, membaca komentar, atau melakukan refresh pada halaman.

jadi jangan kira kalian ngirim data itu cuman setiap kalian posting SG, Ngirim foto atau upload video youtube, engga. Kalian akan terus menerus mengirim data ketika melakukan aktivitas online apa pun itu bentuknya.

nah proses pengiriman data ini juga ga terjadi secara langsung, Agar data bisa sampai dari perangkat client menuju server aplikasi yang dituju, ada serangkaian proses komunikasi yang terjadi, dan banyak perangkat jaringan yang dibutuhkan

*301126*

**Perangkat yang bikin data bisa sampai**

Tadi kita udah tau ada Request-Response Cycle, tapi data itu nggak langsung lompat dari laptop lu ke server Instagram gitu aja. Ada beberapa perangkat yang dilewatin dulu.

(+) Modem / ONT : Perangkat yang nerjemahin sinyal dari ISP (yang bentuknya macem-macem, bisa cahaya di fiber optik, bisa sinyal listrik di kabel koaksial atau telepon) jadi sinyal digital yang bisa dibaca sama perangkat kita, dan sebaliknya. Kotak wifi di rumah yang lampunya kedap-kedip itu sebenarnya gabungan beberapa perangkat sekaligus, salah satunya ya modem ini.

(+) Router : Penghubung antar jaringan. Jaringan rumah kita (laptop, HP, TV) itu satu "dunia kecil", internet itu dunia lain, router yang mutusin ke mana paket data harus pergi lewat tabel routing-nya. Router juga yang ngasih IP otomatis ke tiap device (DHCP) dan yang bikin banyak device di rumah bisa numpang satu IP publik dari ISP (NAT).

(+) Switch : Penghubung antar perangkat dalam satu jaringan yang sama. Kalau router itu gerbang antar jaringan, switch itu kayak resepsionis di dalam gedung yang sama. Dia punya tabel kecil yang nyatet MAC address tiap device nyolok di port mana, jadi data cuma dikirim ke port yang emang dituju, nggak disebar ke semua port kayak hub jaman dulu.

(+) Access Point (AP) : Yang nerjemahin dunia kabel ke dunia wireless. Switch dan router kerjanya lewat kabel LAN, AP nambahin kemampuan biar device bisa nyambung pake sinyal radio (wifi), terus diterusin ke switch/router kayak biasa.

Jadi kalau digambar alurnya kira-kira: HP kita → sinyal radio → AP → kabel → switch → router → ISP → baru ke internet.


---


<p align="center">
  <img width="750" height="422" alt="image-13" src="https://github.com/user-attachments/assets/bef1f390-6b09-4e3a-b1b6-6c326874de90" /><br>
  <i>notes : hub itu cuman switch versi tolol dan ga guna di era skrg jadi skip aje</i>
</p>

<br><br>

