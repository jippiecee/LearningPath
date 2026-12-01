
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

