# Usulan koreksi OCR (dicek Claude terhadap scan resmi, belum direview)

Setiap pasal: halaman scan yang dicek, alasan, lalu diff per kata (`[-lama-]` `{+baru+}`).
Kalau setuju, bilang pasal mana yang di-approve; baru setelah itu `verified=true` diisi.

## PP-55-2022:56
Dicek: PP 20/2026 hlm. 3-4

- OCR: linal/Iinal -> final, (l) -> (1), O,5% -> 0,5%, pekeq'aan -> pekerjaan, penymF -> penyanyi, inJluener -> influencer
- hapus sisa nomor halaman '2 3' dan '4' di tengah huruf b-c
- huruf c kehilangan kata 'penghasilan' di awal
- huruf d ayat (4): kata 'penceramah' hilang dari OCR (ada di scan)
- huruf a dan h dipisah ke baris sendiri

```diff
(1) Atas penghasilan dari usaha yang diterima atau diperoleh Wajib Pajak dalam negeri yang memiliki peredaran bruto tertentu, dikenai Pajak Penghasilan yang bersifat [-linal.-]{+final.+} 
(2) Tarif Pajak Penghasilan yang bersifat final sebagaimana dimaksud pada ayat [-(l)-]{+(1)+}  sebesar [-O,5%-]{+0,5%+}  (nol koma lima persen).
(3) Tidak termasuk penghasilan dari usaha yang dikenai Pajak Penghasilan yang bersifat [-linal-]{+final+}  sebagaimana dimaksud pada ayat (1) sebagai berikut:
a. penghasilan yang diterima atau diperoleh Wajib Pajak orang pribadi dari jasa sehubungan dengan pekerjaan bebas;
b. penghasilan yang diterima atau diperoleh di luar negeri yang pajaknya terutang atau telah dibayar di luar negeri;[-2 3-] 
c.{+penghasilan+}  yang telah dikenai Pajak [-4-] Penghasilan yang bersifat [-Iinal-]{+final+}  dengan ketentuan peraturan perundang-undangan perpajakan tersendiri; dan
d. penghasilan yang dikecualikan sebagai objek pajak.
(4) Jasa sehubungan dengan [-pekeq'aan-]{+pekerjaan+}  bebas sebagaimana dimaksud pada ayat (3) huruf a meliputi:[-a,-]{+a.+}  tenaga ahli yang melakukan pekerjaan bebas, yang terdiri dari pengacara, akuntan, arsitek, dokter, konsultan, notaris, pejabat pembuat akta tanah, penilai, aktuaris, dan tenaga ahli sejenis lainnya;
b. pemain musik, pembawa acara, [-penymF,-]{+penyanyi,+}  pelawak, bintang film, bintang sinetron, bintang iklan, sutradara, kru film, foto model, peragawan/peragawati, pemain drama, penari, pemahat, pelukis, pembuat/pencipta konten pada media yang dibagikan secara daring [-(inJluener-]{+(influencer+}  atau pemengaruh, selebgram, bloger, vloger, dan sejenis lainnya), dan seniman lainnya;
c. olahragawan;
d. penasihat, pengajar, pelatih,{+penceramah,+}  penyuluh, moderator, dan profesi sejenis lainnya;
e. pengarang, peneliti, penerjemah, dan profesi sejenis lainnya;
f. agen iklan;
g. pengawas atau pengelola proyek;[-h,-]{+h.+}  perantara atau orang yang menemukan pelanggan;
i. petugas penjaja barang dagangan;
j. agen asuransi; dan
k. distributor perusahaan pemasaran berjenjang atau penjualan langsung dan kegiatan sejenis lainnya.
```

## PP-55-2022:57
Dicek: PP 20/2026 hlm. 5-6

- OCR angka: Rp4.80O.OOO.OO0,OO -> Rp4.800.000.000,00, 2OlO -> 2010, 4O -> 40, 2O2l -> 2021, (i)/(U/(l) -> (1), Iinal/linal -> final
- kata hilang: 'Penghasilan' (a.2 dan c.1), 'Penghitungan' (c.2), 'Penyelenggaraan' (c.3), 'memperoleh' dan 'peredaran' (huruf e)
- hapus sisa nomor halaman '5' di c.2; ayat (4) diakhiri titik, bukan koma
- kalimat penutup ayat (1) ('yang menerima ...') dipisah dari huruf b

```diff
(1) Wajib Pajak dalam negeri yang memiliki peredaran bruto tertentu yang dikenai Pajak Penghasilan bersifat [-Iinal-]{+final+}  sebagaimana dimaksud dalam Pasal 56 ayat (1) merupakan:
a. Wajib Pajak orang pribadi; dan
b. Wajib Pajak badan berbentuk perseroan perorangan yang didirikan oleh 1 (satu) orang dan koperasi,[--]{++} yang menerima atau memperoleh penghasilan dengan peredaran bruto tidak melebihi [-Rp4.80O.OOO.OO0,OO-]{+Rp4.800.000.000,00+}  (empat miliar delapan ratus juta rupiah) dalam 1 (satu) Tahun Pajak.
(2) Tidak termasuk Wajib Pajak sebagaimana dimaksud pada ayat [-(l)-]{+(1)+}  dalam hal:
a. Wajib Pajak memilih untuk dikenai Pajak Penghasilan berdasarkan:
1. tarif Pasal 17 ayat [-(i)-]{+(1)+}  huruf a Undang-Undang Pajak Penghasilan, untuk Wajib Pajak orang pribadi; atau
2. tarif Pasal 17 ayat [-(U-]{+(1)+}  huruf b Undang-Undang Pajak{+Penghasilan+}  dengan mempertimbangkan Pasal 31E Undang-Undang Pajak Penghasilan, untuk Wajib Pajak badan;
b. Wajib Pajak badan berbentuk perseroan perorangan sebagaimana dimaksud pada ayat (1) huruf b yang didirikan oleh Wajib Pajak orang pribadi yang memiliki keahlian khusus yang menyerahkan jasa yang sejenis dengan jasa sehubungan dengan pekerjaan bebas sebagaimana dimaksud dalam Pasal 56 ayat (4);
c. Wajib Pajak badan sebagaimana dimaksud pada ayat (1) huruf b, yang memperoleh fasilitas Pajak Penghasilan berdasarkan:
1. Pasal 31A Undang-Undang Pajak{+Penghasilan;+} 
2. Peraturan Pemerintah Nomor 94 [-5-] Tahun [-2OlO-]{+2010+}  tentang{+Penghitungan+}  Penghasilan Kena Pajak dan Pelunasan Pajak Penghasilan dalam Tahun Berjalan beserta perubahan atau penggantinya; atau
3. Pasal 75 dan Pasal 78 Peraturan Pemerintah Nomor [-4O-]{+40+}  Tahun [-2O2l-]{+2021+}  tentang{+Penyelenggaraan+}  Kawasan Ekonomi Khusus beserta perubahan atau penggantinya;
d. Wajib Pajak bentuk usaha tetap;
e. Wajib Pajak orang pribadi beserta seluruh Wajib Pajak badan berbentuk perseroan perorangan yang didirikan oleh Wajib Pajak orang pribadi yang bersangkutan, yang telah menerima atau {+memperoleh+} penghasilan dengan{+peredaran+}  bruto sebagaimana dimaksud pada ayat (1) secara keseluruhan jumlahnya melebihi [-Rp4. 80O. OOO. OOO,OO-]{+Rp4.800.000.000,00+}  (empat miliar delapan ratus juta rupiah) dalam 1 (satu) Tahun Pajak; dan
f. Wajib Pajak badan berbentuk koperasi sebagaimana dimaksud pada ayat (1) huruf b yang telah melewati jangka waktu 4 (empat) Tahun Pajak sejak Tahun Pajak Wajib Pajak bersangkutan terdaftar.
(3) Wajib Pajak sebagaimana dimaksud pada ayat (2) huruf a wajib menyampaikan pemberitahuan kepada Direktur Jenderal Pajak.
(4) Wajib Pajak sebagaimana dimaksud pada ayat (2) huruf e dan huruf f serta ayat (3), untuk Tahun Pajak-Tahun Pajak berikutnya tidak dapat dikenai Pajak Penghasilan bersifat [-linal-]{+final+}  berdasarkan Peraturan Pemerintah [-ini,-]{+ini.+} 
(5) Ketentuan mengenai tata cara pemberitahuan sebagaimana dimaksud pada ayat (3) diatur dalam Peraturan Menteri.
```

## PP-55-2022:58
Dicek: PP 20/2026 hlm. 6-8

- penanda ayat (2) hilang total dari OCR; isinya tergabung ke huruf b ayat (1)
- kata hilang: 'menghendaki' (2 huruf a dan b), 'perpajakannya' (2 huruf b)
- hapus catchword 'jumlah, . . a,' yang terulang di huruf a
- OCR: (l) -> (1), I (satu) -> 1 (satu), tida} -> tidak, terLulis -> tertulis, perseroEul -> perseroan

```diff
(1) Besarnya peredaran bruto sebagaimana dimaksud dalam Pasal 57 ayat [-(l)-]{+(1)+}  merupakan:
a.[-jumlah, . . a,-]  jumlah keseluruhan peredaran bruto atas penghasilan dari usaha dan jasa sehubungan dengan pekerjaan bebas dalam [-I-]{+1+}  (satu) tahun dari Tahun Pajak terakhir sebelum Tahun Pajak bersangkutan, baik yang dikenai Pajak Penghasilan yang [-tida}-]{+tidak+}  bersifat final maupun yang bersifat final, termasuk peredaran bruto yang diterima atau diperoleh di luar negeri; dan
b. imbalan atau nilai pengganti berupa uang atau nilai uang yang diterima atau diperoleh dari usaha dan jasa sehubungan dengan pekerjaan bebas sebelum dikurangi potongan penjualan, potongan tunai, [-dan/ atau-]{+dan/atau+}  potongan sejenis.{+(2)+}  Dalam hal Wajib Pajak orang pribadi merupakan suami-istri yang:{+a.+}  [-a-]{+menghendaki+}  perjanjian pemisahan harta dan penghasilan secara [-terLulis;-]{+tertulis;+}  atau
b. istrinya{+menghendaki+}  memilih untuk menjalankan hak dan kewajiban {+perpajakannya+} sendiri,[--]{++} sebagaimana dimaksud dalam Pasal 8 ayat (2) huruf b dan huruf c Undang-Undang Pajak Penghasilan, besarnya peredaran bruto sebagaimana dimaksud pada ayat [-(l)-]{+(1)+}  ditentukan berdasarkan penggabungan peredaran bruto dari suami dan istri.
(3) Penentuan jumlah peredaran bruto sebagaimana dimaksud dalam Pasal 57 ayat (2) huruf e bagi suami-istri sebagaimana dimaksud pada ayat (2), ditentukan berdasarkan penggabungan peredaran bruto dari suami dan istri beserta seluruh Wajib Pajak badan berbentuk [-perseroEul-]{+perseroan+}  perorangan yang didirikan oleh suami dan istri.
```

## PP-20-2026:II
Dicek: PP 20/2026 hlm. 8-10

- struktur hilang: angka 1/2, huruf a-g, dan butir 1)-4) dipecah ke baris sendiri
- huruf c, d, e kehilangan penandanya; teks huruf c sempat tertukar ('yaftgc, d.')
- kata hilang: 'Penyesuaian' (huruf b), 'Penghasilan' (huruf c, e), 'mengetahuinya' dll. di kalimat penutup
- hapus kalimat penutup 'Agar setiap orang ...' (bukan bagian Pasal II) dan sisa header 'Agar _ ll _'
- OCR: P41ak -> Pajak, 2O24/2O25/2O22 -> 2024/2025/2022, 2l -> 2), Pajak2026 -> Pajak 2026, linal/frnal -> final, dll.

```diff
1. Pada saat Peraturan Pemerintah ini mulai berlaku:[-a,-]{+a.+}  Wajib Pajak yang berdasarkan ketentuan Peraturan Pemerintah Nomor 55 Tahun 2022 tentang Penyesuaian Pengaturan di Bidang Pajak Penghasilan yang jangka waktu tertentu pengenaan Pajak Penghasilan yang bersifat final berakhir pada:[--]{++} 1) Tahun [-P41ak-]{+Pajak+}  [-2O24-]{+2024+}  untuk Wajib Pajak orang pribadi, dapat dikenai Pajak Penghasilan yang bersifat [-fi nal-]{+final+}  berdasarkan Peraturan Pemerintah ini untuk Tahun Pajak [-2O25-]{+2025+}  dan Tahun Pajak 2026; atau[-2l-]{+2)+}  Tahun Pajak 2025 untuk Wajib Pajak orang pribadi dan Wajib Pajak badan berbentuk [-persero,rn-]{+perseroan+}  perorangan yang didirikan oleh 1 (satu) orang, dapat dikenai Pajak Penghasilan yang bersifat final berdasarkan Peraturan Pemerintah ini untuk Tahun [-Pajak2026,-]{+Pajak+}  {+2026,+} sepanjang Wajib Pajak yang bersangkutan memenuhi kriteria untuk dikenai Pajak Penghasilan yang bersifat final berdasarkan Peraturan Pemerintah Nomor 55 Tahun 2022 tentang Penyesuaian Pengaturan di Bidang Pajak Penghasilan;
b. Wajib Pajak badan berbentuk koperasi yang terdaftar sebelum Peraturan Pemerintah ini berlaku dan berdasarkan ketentuan Peraturan Pemerintah Nomor 55 Tahun 2022 tentang {+Penyesuaian+} Pengaturan di Bidang Pajak Penghasilan [-yangjangka-]{+yang jangka+}  waktu tertentu pengenaan Pajak Penghasilan yang bersifat final berakhir pada Tahun [-Pajak2O24-]{+Pajak 2024+}  sampai dengan Tahun [-Pajak2O29,-]{+Pajak 2029,+}  dikenai Pajak Penghasilan yang bersifat final berdasarkan Peraturan Pemerintah ini untuk Tahun Pajak 2025 sampai dengan Tahun Pajak 2029 sepanjang Wajib Pajak yang bersangkutan memenuhi kriteria untuk dikenai Pajak Penghasilan yang bersifat final berdasarkan Peraturan Pemerintah Nomor 55 Tahun 2022 tentang Penyesuaian Pengaturan di Bidang Pajak Penghasilan;{+c.+}  surat keterangan dikenai Pajak [-yaftgc,-]{+Penghasilan+}  [-d.-]{+yang+}  bersifat final sebagaimana dimaksud dalam Pasal 63 bagi:[--]{++} 1) Wajib Pajak orang pribadi sebagaimana dimaksud dalam huruf a butir 1), dinyatakan tetap berlaku untuk Tahun Pajak [-2O25-]{+2025+}  dan Tahun Pajak 2026; atau[-2l-]{+2)+}  Wajib Pajak orang pribadi dan Wajib Pajak badan berbentuk perseroan perorangan yang didirikan oleh 1 (satu) orang sebagaimana [-dimalsud-]{+dimaksud+}  dalam huruf a butir 2), dinyatakan tetap berlaku untuk Tahun Pajak 2026,[--]{++} sampai dengan Wajib Pajak yang bersangkutan tidak memenuhi kriteria untuk dikenai Pajak Penghasilan yang bersifat final berdasarkan Peraturan Pemerintah ini;{+d.+}  surat keterangan dikenai Pajak Penghasilan yang bersifat final sebagaimana dimaksud dalam Pasal 63 [-bagr-]{+bagi+}  Wajib Pajak badan berbentuk koperasi sebagaimana dimaksud dalam huruf b, dinyatakan tetap berlaku sampai dengan Wajib Pajak yang bersangkutan tidak memenuhi kriteria untuk dikenai Pajak Penghasilan yang bersifat [-linal-]{+final+}  berdasarkan Peraturan Pemerintah Nomor 55 Tahun 2022 tentang Penyesuaian [-Penghasilan;-]{+Pengaturan+}  di Bidang Pajak [-2 e-]{+Penghasilan;
e.+}  Wajib Pajak badan berbentuk:{+1)+}  [-U-]{+persekutuan+}  [-persekutuankomanditer; 2l-]{+komanditer;
2)+}  firma;[--]{++} 3) perseroan terbatas selain perseroan perorangan yang didirikan oleh 1 (satu) [-or€rng;-]{+orang;+}  atau[--]{++} 4) badan usaha milik desa/badan usaha milik desa bersama,[--]{++} yang berdasarkan ketentuan Peraturan Pemerintah Nomor 55 Tahun 2022 tentang Penyesuaian Pengaturan di Bidang Pajak Penghasilan, jangka waktu tertentu pengenaan Pajak {+Penghasilan+} yang bersifat finalnya belum berakhir, dapat dikenai Pajak Penghasilan yang bersifat [-frnal-]{+final+}  sampai dengan jangka waktu tertentu tersebut [-beralhir,-]{+berakhir,+}  sepanjang Wajib Pajak memenuhi kriteria untuk dikenai Pajak Penghasilan yang bersifat final berdasarkan Peraturan Pemerintah Nomor 55 Tahun 2022 tentang Penyesuaian Pengaturan di Bidang Pajak Penghasilan;
f. Wajib Pajak orang pribadi dan Wajib Pajak badan berbentuk perseroan [-p€rorangan-]{+perorangan+}  yang didirikan oleh 1 (satu) orang sebagaimana dimaksud dalam Pasal 57 ayat (2) huruf b dan huruf e yang dikenai Pajak Penghasilan yang bersifat final berdasarkan ketentuan Peraturan Pemerintah Nomor 55 Tahun 2022 [-tefiang-]{+tentang+}  Penyesuaian Pengaturan di Bidang Pajak Penghasilan, dapat dikenai Pajak Penghasilan yang bersifat [-linal-]{+final+}  berdasarkan Peraturan Pemerintah ini sampai dengan akhir Tahun [-Pajak2026;-]{+Pajak 2026;+} 
g. semua peraturan perundang-undangan yang [-merupalan-]{+merupakan+}  peraturan pelaksanaan dari Peraturan Pemerintah Nomor 55 Tahun 2022 tentang Penyesuaian [-Penga.turan-]{+Pengaturan+}  di Bidang Pajak Penghasilan (Lembaran Negara Republik Indonesia [-Tahrun-]{+Tahun+}  [-2O22-]{+2022+}  Nomor 231, Tambahan Lembaran Negara Republik Indonesia Nomor 6836), dinyatakan masih tetap berlaku sepanjang tidak bertentangan dengan ketentuan dalam Peraturan Pemerintah [-ini,-]{+ini.
2.+}  Peraturan Pemerintah ini mulai berlaku pada tanggal diundangkan.[-Agar _ ll _ Agar setiap orang memerintahkan Peraturan Pemerintah ini dengan penempatannya dalam Lembaran Negara Republik Indonesia.-] 
```

## UU-PPh:7
Dicek: UU 7/2021 hlm. 48-49

- OCR angka: Rp5a.000.000,00 -> Rp54.000.000,00 (PTKP diri sendiri!), Rp54.0O0.000,00 -> Rp54.000.000,00
- Penyesuaianbesarnya -> Penyesuaian besarnya; kalimat penutup ayat (3) dipisah dari huruf b

```diff
(1) Penghasilan Tidak Kena Pajak per tahun diberikan paling sedikit:
a. [-Rp5a.000.000,00-]{+Rp54.000.000,00+}  (lima puluh empat juta rupiah) untuk diri Wajib Pajak orang pribadi;
b. Rp4.500.000,00 (empat juta lima ratus ribu rupiah) tambahan untuk Wajib Pajak yang kawin;
c. [-Rp54.0O0.000,00-]{+Rp54.000.000,00+}  (lima puluh empat juta rupiah) tambahan untuk seorang isteri yang penghasilannya digabung dengan penghasilan suami sebagaimana dimaksud dalam Pasal 8 ayat (1); dan
d. Rp4.500.000,00 (empat juta lima ratus ribu rupiah) tambahan untuk setiap anggota keluarga sedarah dan keluarga semenda dalam garis keturunan lurus serta anak angkat, yang menjadi tanggungan sepenuhnya, paling banyak 3 (tiga) orang untuk setiap keluarga.
(2) Penerapan ketentuan sebagaimana dimaksud pada ayat (1) ditentukan oleh keadaan pada awal tahun pajak atau awal bagian tahun pajak.
(2a) Wajib Pajak orang pribadi yang memiliki peredaran bruto tertentu sebagaimana dimaksud dalam Pasal 4 ayat (2) huruf e tidak dikenai Pajak Penghasilan atas bagian peredaran bruto sampai dengan Rp500.000.000,00 (lima ratus juta rupiah) dalam 1 (satu) tahun pajak.
(3) [-Penyesuaianbesarnya:-]{+Penyesuaian besarnya:+} 
a. Penghasilan Tidak Kena Pajak sebagaimana dimaksud pada ayat (1); dan
b. batasan peredaran bruto tidak dikenai Pajak Penghasilan sebagaimana dimaksud pada ayat (2a),[--]{++} ditetapkan dengan Peraturan Menteri Keuangan setelah dikonsultasikan dengan Dewan Perwakilan Rakyat Republik Indonesia.
```

## UU-PPh:17
Dicek: UU 7/2021 hlm. 56-58

- tabel lapisan PKP ayat (1) huruf a dilinierkan jadi satu baris per lapisan (format usulan, isi sesuai scan)
- OCR: 5o/o/l5o/o/25o/o/3Oo/o/35o/o/22o/o/4Oo/o -> 5%/15%/25%/30%/35%/22%/40%, RpS.000.OO0.000,0O -> Rp5.000.000.000,00 dll.
- Ralryat -> Rakyat, pen5rusunan -> penyusunan, (2cl -> (2c), "(4)'" -> (4)
- kalimat penutup ayat (2b) dipisah dari huruf c

```diff
(1) Tarif pajak yang diterapkan atas Penghasilan Kena Pajak bagi:
a. Wajib Pajak orang pribadi dalam negeri sebagai berikut:[-Lapisan Penghasilan Kena Pajak Tarif Pajak 5o/o (lima persen)-]{+-+}  sampai dengan Rp60.000.000,00 (enam puluh juta [-rupiah)-]{+rupiah): 5% (lima persen)
-+}  di atas [-Rp60.000.000,0O-]{+Rp60.000.000,00+}  (enam puluh juta rupiah) sampai dengan [-Rp25O.000.000,00-]{+Rp250.000.000,00+}  (dua ratus lima puluh juta [-rupiah)-]{+rupiah):+}  [-l5o/o-]{+15%+}  (lima belas persen){+-+}  di atas Rp250.000.000,00 (dua ratus lima puluh juta rupiah) sampai dengan [-Rp5O0.000.000,O0-]{+Rp500.000.000,00+}  (lima ratus juta [-rupiah)-]{+rupiah):+}  [-25o/o-]{+25%+}  (dua puluh lima persen){+-+}  di atas [-Rp500.000.00O,00-]{+Rp500.000.000,00+}  (lima ratus juta rupiah) sampai dengan Rp5.000.000.000,00 (lima miliar [-rupiah)-]{+rupiah):+}  [-3Oo/o-]{+30%+}  (tiga puluh persen){+-+}  di atas [-RpS.000.OO0.000,0O-]{+Rp5.000.000.000,00+}  (lima miliar [-rupiah)-]{+rupiah):+}  [-35o/o-]{+35%+}  (tiga puluh lima persen)
b. Wajib Pajak badan dalam negeri dan bentuk usaha tetap sebesar [-22o/o-]{+22%+}  (dua puluh dua persen) yang mulai berlaku pada tahun pajak 2022.
(2) Tarif sebagaimana dimaksud pada ayat (1) huruf a dapat diubah dengan Peraturan Pemerintah setelah disampaikan oleh pemerintah kepada Dewan Perwakilan [-Ralryat-]{+Rakyat+}  Republik Indonesia untuk dibahas dan disepakati dalam [-pen5rusunan-]{+penyusunan+}  Rancangan Anggaran Pendapatan dan Belanja Negara.
(2a) Dihapus.
(2b) Wajib Pajak badan dalam negeri:
a. berbentuk perseroan terbuka;
b. dengan jumlah keseluruhan saham yang disetor diperdagangkan pada bursa efek di Indonesia paling sedikit [-4Oo/o-]{+40%+}  (empat puluh persen); dan
c. memenuhi persyaratan tertentu,[--]{++} dapat memperoleh tarif sebesar 3% (tiga persen) lebih rendah dari tarif sebagaimana dimaksud pada ayat (1) huruf b.
(2c) Tarif yang dikenakan atas penghasilan berupa dividen yang dibagikan kepada Wajib Pajak orang pribadi dalam negeri adalah paling tinggi sebesar 10% (sepuluh persen) dan bersifat final.
(2d) Ketentuan lebih lanjut mengenai besarnya tarif sebagaimana dimaksud pada ayat [-(2cl-]{+(2c)+}  diatur dengan Peraturan Pemerintah.
(2e) Ketentuan lebih lanjut mengenai persyaratan tertentu sebagaimana dimaksud pada ayat (2b) huruf c diatur dengan atau berdasarkan Peraturan Pemerintah.
(3) Besarnya lapisan Penghasilan Kena Pajak sebagaimana dimaksud pada ayat (1) huruf a dapat diubah dengan Peraturan Menteri Keuangan.
(4) Untuk keperluan penerapan tarif pajak sebagaimana dimaksud pada ayat (1), jumlah Penghasilan Kena Pajak dibulatkan ke bawah dalam ribuan rupiah penuh.
(5) Besarnya pajak yang terutang bagi Wajib Pajak orang pribadi dalam negeri yang terutang pajak dalam bagian tahun pajak sebagaimana dimaksud dalam Pasal 16 ayat [-(4)',-]{+(4),+}  dihitung sebanyak jumlah hari dalam bagian tahun pajak tersebut dibagi 360 (tiga ratus enam puluh) dikalikan dengan pajak yang terutang untuk 1 (satu) tahun pajak.
(6) Untuk keperluan penghitungan pajak sebagaimana dimaksud pada ayat (5), tiap bulan yang penuh dihitung 30 (tiga puluh) hari.
(7) Dengan Peraturan Pemerintah dapat ditetapkan tarif pajak tersendiri atas penghasilan sebagaimana dimaksud dalam Pasal 4 ayat (2), sepanjang tidak melebihi tarif pajak tertinggi sebagaimana tersebut pada ayat (1).
```

## UU-KUP:2
Dicek: UU 7/2021 (bagian KUP)

- SUMBER DIGANTI: versi lama dari UU 28/2007 sudah kedaluwarsa. UU HPP menyisipkan ayat (1a) (NIK sebagai NPWP), menghapus ayat (5), dan menambah ayat (10). data.py sudah diperbaiki, CSV sudah diregenerate
- OCR: ayat (21 -> ayat (2), 'perpaj akan ;' -> 'perpajakan;'

```diff
(1) Setiap Wajib Pajak yang telah memenuhi persyaratan subjektif dan objektif sesuai dengan ketentuan peraturan perundang-undangan perpajakan wajib mendaftarkan diri pada kantor Direktorat Jenderal Pajak yang wilayah kerjanya meliputi tempat tinggal atau tempat kedudukan Wajib Pajak dan kepadanya diberikan Nomor Pokok Wajib Pajak.
(1a) Nomor Pokok Wajib Pajak sebagaimana dimaksud pada ayat (1) bagi Wajib Pajak orang pribadi yang merupakan penduduk Indonesia menggunakan nomor induk kependudukan.
(2) Setiap Wajib Pajak sebagai Pengusaha yang dikenai pajak berdasarkan Undang-Undang Pajak Pertambahan Nilai 1984 dan perubahannya, wajib melaporkan usahanya pada kantor Direktorat Jenderal Pajak yang wilayah kerjanya meliputi tempat tinggal atau tempat kedudukan Pengusaha, dan tempat kegiatan usaha dilakukan untuk dikukuhkan menjadi Pengusaha Kena Pajak.
(3) Direktur Jenderal Pajak dapat menetapkan:
a. tempat pendaftaran dan/atau tempat pelaporan usaha selain yang ditetapkan pada ayat (1) dan ayat [-(21;-]{+(2);+}  dan/atau
b. tempat pendaftaran pada kantor Direktorat Jenderal Pajak yang wilayah kerjanya meliputi tempat tinggal dan kantor Direktorat Jenderal Pajak yang wilayah kerjanya meliputi tempat kegiatan usaha dilakukan, bagi Wajib Pajak orang pribadi pengusaha tertentu.
(4) Direktur Jenderal Pajak menerbitkan Nomor Pokok Wajib Pajak dan/atau mengukuhkan Pengusaha Kena Pajak secara jabatan apabila Wajib Pajak atau Pengusaha Kena Pajak tidak melaksanakan kewajibannya sebagaimana dimaksud pada ayat (1) dan/atau ayat [-(21.-]{+(2).+} 
(4a) Kewajiban perpajakan bagi Wajib Pajak yang diterbitkan Nomor Pokok Wajib Pajak dan/atau yang dikukuhkan sebagai Pengusaha Kena Pajak secara jabatan sebagaimana dimaksud pada ayat (4) dimulai sejak saat Wajib Pajak memenuhi persyaratan subjektif dan objektif sesuai dengan ketentuan peraturan perundang-undangan perpajakan, paling lama 5 (lima) tahun sebelum diterbitkannya Nomor Pokok Wajib Pajak dan/atau dikukuhkannya sebagai Pengusaha Kena Pajak.
(5) Dihapus.
(6) Penghapusan Nomor Pokok Wajib Pajak dilakukan oleh Direktur Jenderal Pajak apabila:
a. diajukan permohonan penghapusan Nomor Pokok Wajib Pajak oleh Wajib Pajak dan/atau ahli warisnya apabila Wajib Pajak sudah tidak memenuhi persyaratan subjektif dan/atau objektif sesuai dengan ketentuan peraturan perundang-undangan [-perpaj akan ;-]{+perpajakan;+} 
b. Wajib Pajak badan dilikuidasi karena penghentian atau penggabungan usaha;
c. Wajib Pajak bentuk usaha tetap menghentikan kegiatan usahanya di Indonesia; atau
d. dianggap perlu oleh Direktur Jenderal Pajak untuk menghapuskan Nomor Pokok Wajib Pajak dari Wajib Pajak yang sudah tidak memenuhi persyaratan subjektif dan/atau objektif sesuai dengan ketentuan peraturan perundang-undangan perpajakan.
(7) Direktur Jenderal Pajak setelah melakukan pemeriksaan harus memberikan keputusan atas permohonan penghapusan Nomor Pokok Wajib Pajak dalam jangka waktu 6 (enam) bulan untuk Wajib Pajak orang pribadi atau 12 (dua belas) bulan untuk Wajib Pajak badan, sejak tanggal permohonan diterima secara lengkap.
(8) Direktur Jenderal Pajak karena jabatan atau atas permohonan Wajib Pajak dapat melakukan pencabutan pengukuhan Pengusaha Kena Pajak.
(9) Direktur Jenderal Pajak setelah melakukan pemeriksaan harus memberikan keputusan atas permohonan pencabutan pengukuhan Pengusaha Kena Pajak dalam jangka waktu 6 (enam) bulan sejak tanggal permohonan diterima secara lengkap.
(10) Dalam rangka penggunaan nomor induk kependudukan sebagai Nomor Pokok Wajib Pajak sebagaimana dimaksud pada ayat (1a), menteri yang menyelenggarakan urusan pemerintahan dalam negeri memberikan data kependudukan dan data balikan dari pengguna kepada Menteri Keuangan untuk diintegrasikan dengan basis data perpajakan.
```

## UU-KUP:9
Dicek: Perppu 2/2022 hlm. 632-634

- hapus sisa nomor ' 1' dan ' 2' di akhir ayat (2) dan (3)
- OCR: berakhimya -> berakhirnya, I (satu) -> 1 (satu), Pbmbetulan -> Pembetulan

```diff
(1) Menteri Keuangan menentukan tanggal jatuh tempo pembayaran dan penyetoran pajak yang terutang untuk suatu saat atau Masa Pajak bagi masing-masing jenis pajak paling lama 15 (lima belas) hari setelah saat terutangnya pajak atau berakhirnya Masa Pajak.
(2) Kekurangan pembayaran pajak yang terutang berdasarkan Surat Pemberitahuan Tahunan Pajak Penghasilan harus dibayar lunas sebelum Surat Pemberitahuan Pajak Penghasilan disampaikan.[-1-] 
(2a) Pembayaran atau penyetoran pajak sebagaimana dimaksud pada ayat (1), yang dilakukan setelah tanggal jatuh tempo pembayaran atau penyetoran pajak, dikenai sanksi administratif berupa bunga sebesar tarif bunga per bulan yang ditetapkan oleh Menteri Keuangan yang dihitung sejak [-berakhimya-]{+berakhirnya+}  tanggal jatuh tempo pembayaran sampai dengan tanggal pembayaran, dan dikenakan paling lama 24 (dua puluh empat) bulan serta bagian dari bulan dihitung penuh 1 (satu) bulan.
(2b) Atas pembayaran atau penyetoran pajak sebagaimana dimaksud pada ayat (2) yang dilakukan setelah tanggal jatuh tempo penyampaian Surat Pemberitahuan Tahunan, dikenai sanksi administratif berupa bunga sebesar tarif bunga per bulan yang ditetapkan oleh Menteri Keuangan yang dihitung sejak berakhirnya batas waktu penyampaian Surat Pemberitahuan Tahunan sampai dengan tanggal pembayaran, dan dikenakan paling lama 24 (dua puluh empat) bulan serta bagian dari bulan dihitung penuh [-I-]{+1+}  (satu) bulan.
(2c) Tarif bunga per bulan yang ditetapkan oleh Menteri Keuangan sebagaimana dimaksud pada ayat (2a) dan ayat (2b) dihitung berdasarkan suku bunga acuan ditambah 5% (lima persen) dan dibagi 12 (dua belas) yang berlaku pada tanggal dimulainya penghitungan sanksi.
(3) Surat Tagihan Pajak, Surat Ketetapan Pajak Kurang Bayar, serta Surat Ketetapan Pajak Kurang Bayar Tambahan, dan Surat Keputusan Keberatan, Surat Keputusan [-Pbmbetulan,-]{+Pembetulan,+}  Putusan Banding, serta Putusan Peninjauan Kembali, yang menyebabkan jumlah pajak yang harus dibayar bertambah, harus dilunasi dalam jangka waktu 1 (satu) bulan sejak tanggal diterbitkan.[-2-] 
(3a) Bagi Wajib Pajak usaha kecil dan Wajib Pajak di daerah tertentu, jangka waktu pelunasan sebagaimana dimaksud pada ayat (3) dapat diperpanjang paling lama menjadi 2 (dua) bulan yang ketentuannya diatur dengan atau berdasarkan Peraturan Menteri Keuangan.
(4) Direktur Jenderal Pajak atas permohonan Wajib Pajak dapat memberikan persetujuan untuk mengangsur atau menunda pembayaran pajak termasuk kekurangan pembayaran sebagaimana dimaksud pada ayat (2) yang pelaksanaannya diatur dengan atau berdasarkan Peraturan Menteri Keuangan.
```

## PMK-168-2023:3
Dicek: PMK 168/2023 hlm. 6-7

- label huruf ayat (2): '1.' -> 'i.', 'J.' -> 'j.' (dipisah ke baris sendiri), '1.' -> 'l.'
- OCR: pensrun -> pensiun

```diff
(1) Penerima penghasilan yang dipotong Pajak Penghasilan Pasal 21 dan/atau Pajak Penghasilan Pasal 26 Sehubungan dengan Pekerjaan, Jasa, atau Kegiatan merupakan wajib pajak orang pribadi, meliputi:
a. Pegawai Tetap;
b. Pensiunan;
c. anggota dewan komisaris atau anggota dewan pengawas yang menerima imbalan secara tidak teratur;
d. Pegawai Tidak Tetap;
e. Bukan Pegawai;
f. Peserta Kegiatan;
g. peserta program [-pensrun-]{+pensiun+}  yang masih berstatus Pegawai; dan
h. Mantan Pegawai.
(2) Bukan Pegawai sebagaimana dimaksud pada ayat (1) huruf e, meliputi:
a. tenaga ahli yang melakukan Pekerjaan Bebas, yang terdiri dari pengacara, akuntan, arsitek, dokter, konsultan, notaris, pejabat pembuat akta tanah, penilai, dan aktuaris;
b. pemain musik, pembawa acara, penyanyi, pelawak, bintang film, bintang sinetron, bintang iklan, sutradara, kru film, foto model, peragawan/peragawati, pemain drama, penari, pemahat, pelukis, pembuat/ pencipta konten pada media yang dibagikan secara daring (influencer, selebgram, blogger, vlogger, dan sejenis lainnya), dan seniman lainnya;
c. olahragawan;
d. penasihat, pengajar, pelatih, penceramah, penyuluh, dan moderator;
e. pengarang, peneliti, dan penerjemah;
f. pemberi jasa dalam segala bidang;
g. agen iklan;
h. pengawas atau pengelola proyek;
[-1.-]{+i.+}  pembawa pesanan atau yang menemukan langganan atau yang menjadi perantara;[-J.-]{+j.+}  petugas penjaja barang dagangan;
k. agen asuransi; dan
[-1.-]{+l.+}  distributor perusahaan pemasaran berjenjang atau penjualan langsung dan kegiatan sejenis lainnya.
(3) Peserta Kegiatan sebagaimana dimaksud pada ayat (1) huruf f, meliputi:
a. peserta perlombaan dalam segala bidang, antara lain perlombaan olahraga, keagamaan, kesenian, ketangkasan, ilmu pengetahuan, teknologi, dan perlombaan lainnya;
b. peserta rapat, konferensi, sidang, pertemuan, kunjungan kerja, seminar, lokakarya, atau pertunjukan, atau kegiatan tertentu lainnya;
c. peserta atau anggota dalam suatu kepanitiaan sebagai Penyelenggara Kegiatan tertentu; atau
d. peserta pendidikan, pelatihan, dan magang.
```

## PMK-168-2023:13
Dicek: PMK 168/2023 hlm. 14-15

- penanda ayat (1) dan (2) hilang dari OCR
- kalimat penutup ayat (2) ('sebagaimana diatur ...') dipisah dari huruf b

```diff
{+(1)+} Tarif pemotongan Pajak Penghasilan Pasal 21 terdiri atas:
a. tarif efektif pemotongan Pajak Penghasilan Pasal 21; dan
b. tarif berdasarkan Pasal 17 ayat (1) huruf a Undang-Undang Pajak Penghasilan.{+(2)+}  Tarif efektif pemotongan Pajak Penghasilan Pasal 21 sebagaimana dimaksud pada ayat (1) huruf a terdiri atas:
a. tarif efektif bulanan; atau
b. tarif efektif harian,[--]{++} sebagaimana diatur dalam peraturan pemerintah yang mengatur mengenai tarif pemotongan Pajak Penghasilan Pasal 21 atas penghasilan sehubungan dengan pekerjaan, jasa, atau kegiatan wajib pajak orang pribadi.
(3) Tarif pemotongan Pajak Penghasilan Pasal 21 berdasarkan tarif Pasal 17 ayat (1) huruf a Undang-Undang Pajak Penghasilan sebagaimana dimaksud pada ayat (1) huruf b digunakan atas penghasilan dari pekerjaan, jasa, atau kegiatan wajib pajak orang pribadi.
```

## Sudah dicek, tidak perlu diubah

- **UU-PPh:14**: UU 36/2008 hlm. 20-21: cocok kata per kata (PDF ini punya lapisan teks digital, bukan OCR)
- **PMK-168-2023:12**: PMK 168/2023 hlm. 13-14: cocok. Kurung tutup yang hilang di '(dua juta lima ratus ribu rupiah,' memang ada di naskah asli

## Belum dicek / perlu kerja manual

- **UU-PPh:4**: BELUM: OCR rusak berat (label huruf d-f dan angka ayat (3) huruf f hilang, ~6 halaman). Perlu dibetulkan manual, jangan dipakai dulu
- **UU-PPh:21**: belum dilihat scan-nya; teks dari lapisan digital UU 36/2008 dan terlihat bersih
- **UU-PPh:25**: belum dilihat scan-nya; teks dari lapisan digital UU 36/2008 dan terlihat bersih
- **UU-KUP:3**: belum dilihat scan-nya; teks UU 28/2007 terlihat bersih
- **UU-KUP:7**: belum dilihat scan-nya; teks UU 28/2007 terlihat bersih
- **UU-KUP:28**: belum dilihat scan-nya; teks UU 28/2007 terlihat bersih
