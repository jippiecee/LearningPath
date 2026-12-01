
*11226*

Pada catatan sebelumnya, kita udah membahas bagaimana proses perangkat bertukar informasi pada jaringan, yang dimulai dari perubahan domain pada dns sampai akhirnya device mengirim HTTP request. Di catatan ini aku akan membahas lebih dalam mengenai protocol HTTP

**HTTP PROTOCOL**
jadi simpel nya HTTP merupakan aturan atau protokol yang mengatur bagaimana Client ( Device ) dan server saling bertukar informasi atau data 

nah dalam protokol ini, ada bagian ayng disebut sebagai **HTTP HEADER**

pada dasarnya header memiliki informasi tambahan mengenai proses pertukaran data yang sedang berlangsung 

dalam HTTP header ini, terdapat banyak field yang masing masing berfungsi untuk menjelaskan informasi tertentu dalam komunkasi antar jaringan

**HTTP HEADER** biasanya dibagi menjadi dua 
- Request header : Berisi informasi tambahan yang dikirim client menuju server melalui http request. 
- Response header : berisi informasi tambahan yang dikirimkan oleh server kepada client melalui *HTTP response*
  
nah hari ini aku akan mencatatat beberapa field yang menurut ku penting untuk diingat kedepan nya

*note: aku akan menggunakana beberapa fitur linux untuk mempermudah pembelajaran kita hari ini*

kita akan mencoba untuk mengakses instagarm.com melalui terminal linux, dengan ini kita bisa mendapatkan informasi mengenai 2 HTTP Header pada proses tersebut

lakukan ini di linux untuk mengakses informasi tertentu :

*Curl -I instagram.com* - memberikan informasi tentang rensponse header

*Curl -v instagram.com - memberikan informasi tentang keduanya*
Request header akan ditandai dengan tanda < 
Rensponse header akan ditandai dengan tanda > 

<img width="738" height="472" alt="Screenshot from 2026-12-01 20-01-50" src="https://github.com/user-attachments/assets/7b812ce2-c42b-4318-a906-ac91aa92b5fd" />



seperti yang bisa kalian liat digambar, ini merupakan kedua informasi mengenai Request Header dan Response Header
kita akan mulai membahas field pada Request header terlebih dahulu 

- Host: Instagram.com : menunjukkan alamat domain server yang ingin dituju oleh client, yaitu Instagram.com.
- User-Agent: curl/8.5.0 : Menunjukkan aplikasi atau tool yang digunakan oleh client untuk mengirimkan request, yaitu cURL versi 8.5.0.
- Accept: Menunjukkan bahwa client dapat menerima semua jenis format konten dari server.


Sebenarnya, ada lebih dari 3 field penting yang perlu diingat dalam Request Header. Namun, field lainnya tidak muncul pada contoh di atas karena kita hanya menggunakan perintah curl -v dengan request sederhana tanpa menambahkan header tambahan secara manual.

Beberapa field lain yang mungkin muncul dan perlu diingat pada Request Header, antara lain:

- **Authorization:** Digunakan untuk mengirimkan informasi autentikasi seperti token atau kredensial agar server dapat memverifikasi identitas client.
- **Cookie:** Digunakan untuk mengirimkan data cookie dari client kepada server, biasanya untuk mempertahankan sesi pengguna.
- **Content-Type:** Menunjukkan jenis format data yang dikirimkan oleh client kepada server, misalnya application/json.
- **Content-Length:** Menunjukkan ukuran atau panjang data yang dikirimkan oleh client dalam satuan byte.
- **Referer:** Menunjukkan alamat halaman sebelumnya yang menjadi asal client melakukan request.
- **Accept-Encoding:** Menunjukkan jenis metode kompresi respons yang dapat diterima oleh client, seperti gzip atau br.
- **Accept-Language:** Menunjukkan preferensi bahasa yang diinginkan oleh client ketika menerima respons dari server.

Perlu diingat bahwa field-field tersebut tidak selalu muncul dalam setiap Request Header. Keberadaannya bergantung pada jenis request, aplikasi yang digunakan, serta kebutuhan komunikasi antara client dan server.

<img width="739" height="489" alt="Screenshot from 2026-12-01 20-10-36" src="https://github.com/user-attachments/assets/d56b90dc-78cf-4d7e-bf3d-a250feccf4e5" />

nah sekarang kita akan membahas field pada response header


