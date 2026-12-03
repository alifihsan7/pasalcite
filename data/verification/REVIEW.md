# Usulan verifikasi batch 3 (dicek Claude terhadap sumber resmi, belum direview)

Batch 1 dan 2 sudah di-approve; isinya ada di git history file ini.

Batch 3 = pasal korpus v2 yang paling mungkin jadi gold citation atau dasar kalkulator, plus PP 34/2017 Pasal 3
(siapa yang memotong PPh sewa) dan PP 58/2023 Pasal 5 (teks lamanya rusak). Sumber berlaku: Perppu 2/2022 untuk
UU PPh Pasal 2; UU HPP untuk UU PPh Pasal 6, 9 ayat (1) dan UU PPN Pasal 7, 9A; UU 36/2008 untuk UU PPh 8, 9 ayat (2), 23.

Setiap pasal: sumber yang dicek, alasan, lalu diff per kata (`[-lama-]` `{+baru+}`; ganti baris ditampilkan apa adanya).
Kalau setuju, bilang pasal mana yang di-approve; baru setelah itu `verified=true` diisi.

## PP-58-2023:2
Dicek: PP 58/2023 hlm. 3-5, scan

- OCR: ttdak -> tidak, 'sebanyak I (satu)' -> 'sebanyak 1 (satu)'
- kata lainnya dan struktur ayat (1)-(6) sudah sama dengan scan

```diff
(1) Tarif pemotongan Pajak Penghasilan Pasal 21 terdiri atas:
a. tarif berdasarkan Pasal 17 ayat (1) huruf a Undang-Undang Pajak Penghasilan; dan
b. tarif efektif pemotongan Pajak Penghasilan Pasal 21.
(2) Tarif efektif pemotongan Pajak Penghasilan Pasal 21 sebagaimana dimaksud pada ayat (1) huruf b terdiri atas:
a. tarif efektif bulanan; atau
b. tarif efektif harian.
(3) Tarif efektif bulanan sebagaimana dimaksud pada ayat (2) huruf a dikategorikan berdasarkan besarnya Penghasilan Tidak Kena Pajak sesuai status perkawinan dan jumlah tanggungan Wajib Pajak pada awal tahun pajak.
(4) Kategori tarif efektif bulanan sebagaimana dimaksud pada ayat (3) terdiri atas:
a. kategori A diterapkan atas penghasilan bruto bulanan yang diterima atau diperoleh penerima penghasilan dengan status Penghasilan Tidak Kena Pajak:
1. tidak kawin tanpa tanggungan;
2. [-ttdak-]{+tidak+} kawin dengan jumlah tanggungan sebanyak 1 (satu) orang; atau
3. kawin tanpa tanggungan.
b. kategori B diterapkan atas penghasilan bruto bulanan yang diterima atau diperoleh penerima penghasilan dengan status Penghasilan Tidak Kena Pajak:
1. tidak kawin dengan jumlah tanggungan sebanyak 2 (dua) orang;
2. tidak kawin dengan jumlah tanggungan sebanyak 3 (tiga) orang;
3. kawin dengan jumlah tanggungan sebanyak [-I-]{+1+} (satu) orang; atau
4. kawin dengan jumlah tanggungan sebanyak 2 (dua) orang.
c. kategori C diterapkan atas penghasilan bruto bulanan yang diterima atau diperoleh penerima penghasilan dengan status Penghasilan Tidak Kena Pajak kawin dengan jumlah tanggungan sebanyak 3 (tiga) orang.
(5) Perincian atas tarif efektif bulanan dari masing-masing kategori sebagaimana dimaksud pada ayat (4) beserta besaran penghasilan bruto bulanan untuk masing-masing tarif dimaksud sebagaimana tercantum dalam Lampiran huruf A, huruf B, dan huruf C yang merupakan bagian yang tidak terpisahkan dari Peraturan Pemerintah ini.
(6) Perincian atas tarif efektif harian sebagaimana dimaksud pada ayat (2) huruf b beserta besaran penghasilan bruto harian untuk masing-masing tarif dimaksud sebagaimana tercantum dalam Lampiran huruf D yang merupakan bagian yang tidak terpisahkan dari Peraturan Pemerintah ini.
```

## PP-58-2023:5
Dicek: PP 58/2023 hlm. 5, scan

- ditambahkan ke batch 3: teks lama urutan katanya acak dan tercampur kalimat penutup 'Agar setiap orang mengetahuinya'
- ditulis ulang dari scan

Teks lama:

```
Peraturan Pemerintah ini tanggal I Jamtari2024. mulai berlaku pada Agar setiap pengundangan penempatannya Indonesia. orang mengeta , memerintahkan Peraturan Pemerintah ini dengan dalam Lembaran Negara Republik
```

Teks baru:

```
Peraturan Pemerintah ini mulai berlaku pada tanggal 1 Januari 2024.
```

## PP-34-2017:2
Dicek: PP 34/2017 hlm. 3, scan

- struktur: penanda ayat (1), (2), (3) hilang karena nomor ayat dicetak di kolom terpisah; dipulihkan sesuai scan
- OCR: ayat (l) -> ayat (1), penghasiian -> penghasilan, darijasa -> dari jasa

```diff
{+(1)+} Atas penghasilan dari persewaan tanah dan/atau Bangunan baik sebagian maupun seluruh Bangunan yang diterima atau diperoleh orang pribadi atau badan dikenai Pajak Penghasilan yang bersifat final.
{+(2)+} Penghasilan sebagaimana dimaksud pada ayat [-(l)-]{+(1)+} termasuk penghasilan yang diterima atau diperoleh orang pribadi atau badan pemegang hak atas tanah dari Investor terkait dengan pelaksanaan perjanjian Bangun Guna Serah, meliputi:
a. [-penghasiian-]{+penghasilan+} atas pembayaran berkala selama masa perjanjian Bangun Guna Serah;
b. penghasilan dalam bentuk Bangunan yang diserahkan sebelum perjanjian Bangun Guna Serah berakhir;
c. penghasilan dalam bentuk Bangunan yang diserahkan atau seharusnya diserahkan pada saat perjanjian Bangun Guna Serah berakhir; dan/atau
d. penghasilan lain terkait perjanjian Bangun Guna Serah, termasuk pembayaran terkait bagi hasil penggunaan Bangunan dan denda perjanjian Bangun Guna Serah.
{+(3)+} Penghasilan sebagaimana dimaksud pada ayat (1), tidak termasuk penghasilan yang diterima atau diperoleh [-darijasa-]{+dari jasa+} pelayanan penginapan beserta akomodasinya.
```

## PP-34-2017:3
Dicek: PP 34/2017 hlm. 4, scan

- ditambahkan ke batch 3 karena mengatur siapa yang memotong PPh sewa
- ditulis ulang dari scan: teks lama diawali sisa kop halaman ('t2t REPU BLIK IN DO N ESIA Pasal 3') dan penanda ayat hilang

```diff
[-t2t REPU BLIK IN DO N ESIA Pasal 3-]{+(1)+} Atas penghasilan sebagaimana dimaksud dalam Pasal 2 ayat (1) yang diterima atau diperoleh dari Penyewa yang bertindak atau ditunjuk sebagai Pemotong Pajak Penghasilan, wajib dipotong Pajak Penghasilan oleh Penyewa.
{+(2)+} Pemotong pajak sebagaimana dimaksud pada ayat (1) meliputi badan pemerintah, subjek pajak badan [-daiam-]{+dalam+} negeri, penyelenggara kegiatan, bentuk usaha tetap, kerja sama operasi, perwakilan perusahaan luar negeri lainnya, dan orang pribadi sebagai wajib pajak dalam negeri yang ditunjuk oleh Direktur Jenderal Pajak, Kementerian Keuangan.
{+(3)+} Dalam hal Penyewa bukan sebagai pemotong pajak, Pajak Penghasilan yang terutang wajib dibayar sendiri oleh orang pribadi atau badan yang menerima atau memperoleh penghasilan.
{+(4)+} Wajib Pajak yang melakukan pemotongan dan membayar sendiri Pajak Penghasilan yang terutang wajib menyetorkan dan melaporkan Pajak Penghasilan tersebut.
{+(5)+} Ketentuan lebih lanjut mengenai tata cara pemotongan, penyetoran, pelaporan, dan penunjukan Wajib Pajak orang pribadi sebagai Pemotong [-Paj ak-]{+Pajak+} Penghasilan, diatur dengan Peraturan Menteri Keuangan.
```

## PP-34-2017:4
Dicek: PP 34/2017 hlm. 4-5, scan

- hapus sisa ganti halaman: '(4) (s)', '(2) Jumlah q,D (2t REPUBLIK IN DO N ESIA'
- struktur: penanda ayat (3) dan (4) dipulihkan
- OCR: Paj ak -> Pajak, 10olo -> 10%, ayat (l) -> ayat (1)

```diff
(1) Besarnya [-Paj ak-]{+Pajak+} Penghasilan sebagaimana dimaksud dalam Pasal 2 ayat (1) sebesar [-10olo-]{+10%+} (sepuluh persen) dari jumlah bruto nilai persewaan tanah dan/atau Bangunan.
[-(4) (s)-](2)[-Jumlah q,D (2t REPUBLIK IN DO N ESIA-] Jumlah bruto nilai persewaan tanah dan/atau Bangunan sebagaimana dimaksud pada ayat (1) merupakan semua jumlah yang dibayarkan atau yang diakui sebagai utang oleh Penyewa dengan nama dan dalam bentuk apapun yang berkaitan dengan tanah dan/atau Bangunan yang disewa termasuk biaya perawatan, biaya pemeliharaan, biaya keamanan, biaya layanan, dan biaya fasilitas lainnya, baik yang perjanjiannya dibuat secara terpisah maupun yang disatukan.
{+(3)+} Jumlah bruto nilai persewaan tanah dan/atau Bangunan sebagaimana dimaksud pada ayat [-(l)-]{+(1)+} atas penghasilan yang diterima atau diperoleh orang pribadi atau badan dalam bentuk Bangunan sebagaimana dimaksud dalam Pasal 2 ayat (2) huruf b dan huruf c merupakan nilai Bangunan yang diterima oleh pemegang hak atas tanah dari Investor.
{+(4)+} Nilai Bangunan sebagaimana dimaksud pada ayat (3) ditentukan berdasarkan nilai yang tertinggi antara nilai pasar dan nilai jual objek pajak Bangunan.
```

## UU-PPh:2
Dicek: Perppu 2/2022 hlm. 623-626, scan

- sisa ganti halaman dibuang: 'd-t 1' setelah ayat (3) huruf a angka 2, dan baris kata tangkap 'd. badan . , .'
- struktur: 'yang: l bertempat' -> angka 1 di baris sendiri; kalimat penutup ayat (4) huruf c dan huruf d dipindah ke baris sendiri
- OCR: pembentukannyaberdasarkanketentuan -> pembentukannya berdasarkan ketentuan; '1. proyek konstruksi' -> 'l.' (huruf l)

```diff
(1) Yang menjadi subjek pajak adalah:
a. 1. orang pribadi; dan
2. warisan yang belum terbagi sebagai satu kesatuan menggantikan yang berhak;
b. badan; dan
c. bentuk usaha tetap.
(1a) Bentuk usaha tetap merupakan subjek pajak yang perlakuan perpajakannya dipersamakan dengan subjek pajak badan.
(2) Subjek pajak dibedakan menjadi subjek pajak dalam negeri dan subjek pajak luar negeri.
(3) Subjek pajak dalam negeri adalah:
a. orang pribadi, baik yang merupakan Warga Negara Indonesia maupun warga negara asing yang:
[-l-]{+1.+} bertempat tinggal di Indonesia;
2. berada di Indonesia lebih dari 183 (seratus delapan puluh tiga) hari dalam jangka waktu 12 (dua belas) bulan; atau[-d-t 1-]
3. dalam suatu tahun pajak berada di Indonesia dan mempunyai niat untuk bertempat tinggal di Indonesia;
b. badan yang didirikan atau bertempat kedudukan di Indonesia, kecuali unit tertentu dari badan pemerintah yang memenuhi kriteria:
1. [-pembentukannyaberdasarkanketentuan-]{+pembentukannya berdasarkan ketentuan+} peraturan perundang-undangan;
2. pembiayaannya bersumber dari Anggaran Pendapatan dan Belanja Negara atau Anggaran Pendapatan dan Belanja Daerah;
3. penerimaannya dimasukkan dalam anggaran Pemerintah Pusat atau Pemerintah Daerah; dan
4. pembukuannya diperiksa oleh aparat pengawasan fungsional negara; dan
c. warisan yang belum terbagi sebagai satu kesatuan menggantikan yang berhak.
(4) Subjek pajak luar negeri adalah:
a. orang pribadi yang tidak bertempat tinggal di Indonesia;
b. warga negara asing yang berada di Indonesia tidak lebih dari 183 (seratus delapan puluh tiga) hari dalam jangka waktu 12 (dua belas) bulan;
c. Warga Negara Indonesia yang berada di luar Indonesia lebih dari 183 (seratus delapan puluh tiga) hari dalam jangka waktu 12 (dua belas) bulan serta memenuhi persyaratan:
1. tempat tinggal;
2. pusat kegiatan utama;
3. tempat menjalankan kebiasaan;
4. status subjek pajak; dan/atau
5. persyaratan tertentu lainnya,
yang ketentuan lebih lanjut mengenai persyaratan tersebut diatur dalam Peraturan Menteri Keuangan; dan
d. badan [-. , .
d. badan-]yang tidak didirikan dan tidak bertempat kedudukan di Indonesia,
yang menjalankan usaha atau melakukan kegiatan melalui bentuk usaha tetap di Indonesia atau yang dapat menerima atau memperoleh penghasilan dari Indonesia tidak dari menjalankan usaha atau melakukan kegiatan melalui bentuk usaha tetap di Indonesia.
(5) Bentuk usaha tetap adalah bentuk usaha yang dipergunakan oleh orang pribadi sebagaimana dimaksud pada ayat (4) huruf a, huruf b, dan huruf c, dan badan sebagaimana dimaksud pada ayat (4) huruf d untuk menjalankan usaha atau melakukan kegiatan di Indonesia yang dapat berupa:
a. tempat kedudukan manajemen;
b. cabang perusahaan;
c. kantor perwakilan;
d. gedung kantor;
e. pabrik;
f. bengkel;
g. gudang;
h. ruang untuk promosi dan penjualan;
i. pertambangan dan penggalian sumber alam;
j. wilayah kerja pertambangan minyak dan gas bumi;
k. perikanan, peternakan, pertanian, perkebunan, atau kehutanan;
[-1.-]{+l.+} proyek konstruksi, instalasi, atau proyek perakitan;
m. pemberian jasa dalam bentuk apa pun oleh pegawai atau orang lain sepanjang dilakukan lebih dari 60 (enam puluh) hari dalam jangka waktu 12 (dua belas) bulan;
n. orang atau badan yang bertindak selaku agen yang kedudukannya tidak bebas;
o. agen atau pegawai dari perusahaan asuransi yang tidak didirikan dan tidak bertempat kedudukan di Indonesia yang menerima premi asuransi atau menanggung risiko di Indonesia; dan
p. komputer, agen elektronik, atau peralatan otomatis yang dimiliki, disewa, atau digunakan oleh penyelenggara transaksi elektronik untuk menjalankan kegiatan usaha melalui internet.
(6) Tempat tinggal orang pribadi atau tempat kedudukan badan ditetapkan oleh Direktur Jenderal Pajak menurut keadaan yang sebenarnya.
```

## UU-PPh:6
Dicek: UU 7/2021 (HPP) hlm. 45-48, scan

- sisa ganti halaman dibuang: '1 m n o p 2' setelah 'termasuk:'
- struktur: '6, premi asuransi' dipisah jadi baris angka 6 sendiri
- OCR: Paiak -> Pajak; huruf '1.' sebelum 'sumbangan fasilitas pendidikan' -> 'l.' (huruf l, urutan k-l-m)

```diff
(1) Besarnya Penghasilan Kena Pajak bagi Wajib Pajak dalam negeri dan bentuk usaha tetap, ditentukan berdasarkan penghasilan bruto dikurangi biaya untuk mendapatkan, menagih, dan memelihara penghasilan, termasuk:[-1 m n o p 2-]
a. biaya yang secara langsung atau tidak langsung berkaitan dengan kegiatan usaha, antara lain:
1. biaya pembelian bahan;
2. biaya berkenaan dengan pekerjaan atau jasa termasuk upah, gaji, honorarium, bonus, gratifikasi, dan tunjangan yang diberikan dalam bentuk uang;
3. bunga, sewa, dan royalti;
4. biaya perjalanan;
5. biaya pengolahan limbah;
[-6,-]{+6.+} premi asuransi;
7. biaya promosi dan penjualan;
8. biaya administrasi; dan
9. pajak kecuali Pajak Penghasilan;
b. penyusutan atas pengeluaran untuk memperoleh harta berwujud dan amortisasi atas pengeluaran untuk memperoleh hak dan atas biaya lain yang mempunyai masa manfaat lebih dari 1 (satu) tahun sebagaimana dimaksud dalam Pasal 11 dan Pasal 11A;
c. iuran kepada dana pensiun yang pendiriannya telah disahkan oleh Otoritas Jasa Keuangan;
d. kerugian karena penjualan atau pengalihan harta yang dimiliki dan digunakan dalam perusahaan atau yang dimiliki untuk mendapatkan, menagih, dan memelihara penghasilan;
e. kerugian selisih kurs mata uang asing;
f. biaya penelitian dan pengembangan perusahaan yang dilakukan di Indonesia;
g. biaya beasiswa, magang, dan pelatihan;
h. piutang yang nyata-nyata tidak dapat ditagih dengan syarat:
1. telah dibebankan sebagai biaya dalam laporan laba rugi komersial;
2. Wajib Pajak harus menyerahkan daftar piutang yang tidak dapat ditagih kepada Direktorat Jenderal [-Paiak;-]{+Pajak;+} dan
3. telah diserahkan perkara penagihannya kepada Pengadilan Negeri atau instansi pemerintah yang menangani piutang negara; atau adanya perjanjian tertulis mengenai penghapusan piutang/ pembebasan utang antara kreditur dan debitur yang bersangkutan; atau telah dipublikasikan dalam penerbitan umum atau khusus; atau adanya pengakuan dari debitur bahwa utangnya telah dihapuskan untuk jumlah utang tertentu;
4. syarat sebagaimana dimaksud pada angka 3 tidak berlaku untuk penghapusan piutang tak tertagih debitur kecil sebagaimana dimaksud dalam Pasal 4 ayat (1) huruf k;
i. sumbangan dalam rangka penanggulangan bencana nasional yang ketentuannya diatur dengan Peraturan Pemerintah;
j. sumbangan dalam rangka penelitian dan pengembangan yang dilakukan di Indonesia yang ketentuannya diatur dengan Peraturan Pemerintah;
k. biaya pembangunan infrastruktur sosial yang ketentuannya diatur dengan Peraturan Pemerintah;
[-1.-]{+l.+} sumbangan fasilitas pendidikan yang ketentuannya diatur dengan Peraturan Pemerintah;
m. sumbangan dalam rangka pembinaan olahraga yang ketentuannya diatur dengan Peraturan Pemerintah; dan
n. biaya penggantian atau imbalan yang diberikan dalam bentuk natura dan/atau kenikmatan.
(2) Apabila penghasilan bruto setelah pengurangan sebagaimana dimaksud pada ayat (1) didapat kerugian, kerugian tersebut dikompensasikan dengan penghasilan mulai tahun pajak berikutnya berturut-turut sampai dengan 5 (lima) tahun.
(3) Kepada orang pribadi sebagai Wajib Pajak dalam negeri diberikan pengurangan berupa Penghasilan Tidak Kena Pajak sebagaimana dimaksud dalam Pasal 7.
```

## UU-PPh:9
Dicek: UU 7/2021 (HPP) hlm. 49-51, scan (ayat (2) tidak diubah HPP, teksnya sama dengan scan hlm. 51)

- OCR: piurang -> piutang, dendayang -> denda yang, ketentuah -> ketentuan
- struktur: 'yang memenuhi persyaratan tertentu;' berlaku untuk semua angka 1-6, jadi dipindah ke baris sendiri

```diff
(1) Untuk menentukan besarnya Penghasilan Kena Pajak bagi Wajib Pajak dalam negeri dan bentuk usaha tetap tidak boleh dikurangkan:
a. pembagian laba dengan nama dan dalam bentuk apapun seperti dividen, termasuk dividen yang dibayarkan oleh perusahaan asuransi kepada pemegang polis, dan pembagian sisa hasil usaha koperasi;
b. biaya yang dibebankan atau dikeluarkan untuk kepentingan pribadi pemegang saham, sekutu, atau anggota;
c. pembentukan atau pemupukan dana cadangan, kecuali:
1. cadangan piutang tak tertagih untuk usaha bank dan badan usaha lain yang menyalurkan kredit, sewa guna usaha dengan hak opsi, perusahaan pembiayaan konsumen, dan perusahaan anjak [-piurang-]{+piutang+} yang dihitung berdasarkan standar akuntansi keuangan yang berlaku dengan batasan tertentu setelah berkoordinasi dengan Otoritas Jasa Keuangan;
2. cadangan untuk usaha asuransi termasuk cadangan bantuan sosial yang dibentuk oleh Badan Penyelenggara Jaminan Sosial;
3. cadangan penjaminan untuk Lembaga Penjamin Simpanan;
4. cadangan biaya reklamasi untuk usaha pertambangan;
5. cadangan biaya penanaman kembali untuk usaha kehutanan; dan
6. cadangan biaya penutupan dan pemeliharaan tempat pembuangan limbah industri untuk usaha pengolahan limbah industri,
yang memenuhi persyaratan tertentu;
d. premi asuransi kesehatan, asuransi kecelakaan, asuransi jiwa, asuransi dwiguna, dan asuransi beasiswa, yang dibayar oleh Wajib Pajak orang pribadi, kecuali jika dibayar oleh pemberi kerja dan premi tersebut dihitung sebagai penghasilan bagi Wajib Pajak yang bersangkutan;
e. dihapus;
f. jumlah yang melebihi kewajaran yang dibayarkan kepada pemegang saham atau kepada pihak yang mempunyai hubungan istimewa sebagai imbalan sehubungan dengan pekerjaan yang dilakukan;
g. harta yang dihibahkan, bantuan atau sumbangan, dan warisan sebagaimana dimaksud dalam Pasal 4 ayat (3) huruf a dan huruf b, kecuali sumbangan sebagaimana dimaksud dalam Pasal 6 ayat (1) huruf i sampai dengan huruf m serta zakat yang diterima oleh badan amil zakat atau lembaga amil zakat yang dibentuk atau disahkan oleh pemerintah atau sumbangan keagamaan yang sifatnya wajib bagi pemeluk agama yang diakui di Indonesia, yang diterima oleh lembaga keagamaan yang dibentuk atau disahkan oleh pemerintah, yang ketentuannya diatur dengan atau berdasarkan Peraturan Pemerintah;
h. Pajak Penghasilan;
i. biaya yang dibebankan atau dikeluarkan untuk kepentingan pribadi Wajib Pajak atau orang yang menjadi tanggungannya;
j. gaji yang dibayarkan kepada anggota persekutuan, firma, atau perseroan komanditer yang modalnya tidak terbagi atas saham;
k. sanksi administratif berupa bunga, denda, dan kenaikan serta sanksi pidana berupa [-dendayang-]{+denda yang+} berkenaan dengan pelaksanaan [-ketentuah-]{+ketentuan+} peraturan perundang-undangan di bidang perpajakan.
(2) Pengeluaran untuk mendapatkan, menagih, dan memelihara penghasilan yang mempunyai masa manfaat lebih dari 1 (satu) tahun tidak dibolehkan untuk dibebankan sekaligus, melainkan dibebankan melalui penyusutan atau amortisasi sebagaimana dimaksud dalam Pasal 11 atau Pasal 11A.
```

## UU-PPh:23
Dicek: UU 36/2008 teks digital

- kata-katanya sudah sama dengan PDF
- struktur: 'ayat (1)' yang terpotong ke baris baru disambung lagi; spasi ganda setelah (2) dibuang

```diff
(1) Atas penghasilan tersebut di bawah ini dengan nama dan dalam bentuk apa pun yang dibayarkan, disediakan untuk dibayarkan, atau telah jatuh tempo pembayarannya oleh badan pemerintah, subjek pajak badan dalam negeri, penyelenggara kegiatan, bentuk usaha tetap, atau perwakilan perusahaan luar negeri lainnya kepada Wajib Pajak dalam negeri atau bentuk usaha tetap, dipotong pajak oleh pihak yang wajib membayarkan:
a. sebesar 15% (lima belas persen) dari jumlah bruto atas:
1. dividen sebagaimana dimaksud dalam Pasal 4 ayat (1) huruf g;
2. bunga sebagaimana dimaksud dalam Pasal 4 ayat (1) huruf f;
3. royalti; dan
4. hadiah, penghargaan, bonus, dan sejenisnya selain yang telah dipotong Pajak Penghasilan sebagaimana dimaksud dalam Pasal 21 ayat (1) huruf e;
b. dihapus;
c. sebesar 2% (dua persen) dari jumlah bruto atas:
1. sewa dan penghasilan lain sehubungan dengan penggunaan harta, kecuali sewa dan penghasilan lain sehubungan dengan penggunaan harta yang telah dikenai Pajak Penghasilan sebagaimana dimaksud dalam Pasal 4 ayat (2); dan
2. imbalan sehubungan dengan jasa teknik, jasa manajemen, jasa konstruksi, jasa konsultan, dan jasa lain selain jasa yang telah dipotong Pajak Penghasilan sebagaimana dimaksud dalam Pasal 21.
(1a) Dalam hal Wajib Pajak yang menerima atau memperoleh penghasilan sebagaimana dimaksud pada ayat (1) tidak memiliki Nomor Pokok Wajib Pajak, besarnya tarif pemotongan adalah lebih tinggi 100% (seratus persen) daripada tarif sebagaimana dimaksud pada ayat (1).
(2) Ketentuan lebih lanjut mengenai jenis jasa lain sebagaimana dimaksud pada ayat (1) huruf c angka 2 diatur dengan atau berdasarkan Peraturan Menteri Keuangan.
(3) Orang pribadi sebagai Wajib Pajak dalam negeri dapat ditunjuk oleh Direktur Jenderal Pajak untuk memotong pajak sebagaimana dimaksud pada ayat (1).
(4) Pemotongan pajak sebagaimana dimaksud pada ayat (1) tidak dilakukan atas:
a. penghasilan yang dibayar atau terutang kepada bank;
b. sewa yang dibayarkan atau terutang sehubungan dengan sewa guna usaha dengan hak opsi;
c. dividen sebagaimana dimaksud dalam Pasal 4 ayat (3) huruf f dan dividen yang diterima oleh orang pribadi sebagaimana dimaksud dalam Pasal 17 ayat (2c);
d. dihapus;
e. bagian laba sebagaimana dimaksud dalam Pasal 4 ayat (3) huruf i;
f. sisa hasil usaha koperasi yang dibayarkan oleh koperasi kepada anggotanya;
g. dihapus; dan
h. penghasilan yang dibayar atau terutang kepada badan usaha atas jasa keuangan yang berfungsi sebagai penyalur pinjaman dan/atau pembiayaan yang diatur dengan Peraturan Menteri Keuangan.
```

## UU-PPN:7
Dicek: UU 7/2021 (HPP) hlm. 67-68, scan

- OCR: Januari2025 -> Januari 2025, Ratryat -> Rakyat

```diff
(1) Tarif Pajak Pertambahan Nilai yaitu:
a. sebesar 11% (sebelas persen) yang mulai berlaku pada tanggal 1 April 2022;
b. sebesar 12% (dua belas persen) yang mulai berlaku paling lambat pada tanggal 1 [-Januari2025.-]{+Januari 2025.+}
(2) Tarif Pajak Pertambahan Nilai sebesar 0% (nol persen) diterapkan atas:
a. ekspor Barang Kena Pajak Berwujud;
b. ekspor Barang Kena Pajak Tidak Berwujud; dan
c. ekspor Jasa Kena Pajak.
(3) Tarif Pajak Pertambahan Nilai sebagaimana dimaksud pada ayat (1) dapat diubah menjadi paling rendah 5% (lima persen) dan paling tinggi 15% (lima belas persen).
(4) Perubahan tarif Pajak Pertambahan Nilai sebagaimana dimaksud pada ayat (3) diatur dengan Peraturan Pemerintah setelah disampaikan oleh Pemerintah kepada Dewan Perwakilan [-Ratryat-]{+Rakyat+} Republik Indonesia untuk dibahas dan disepakati dalam penyusunan Rancangan Anggaran Pendapatan dan Belanja Negara.
```

## UU-PPN:9A
Dicek: UU 7/2021 (HPP) hlm. 76, scan

- kata-katanya sudah sama dengan scan
- struktur: 'dapat memungut ...' berlaku untuk huruf a-c, jadi dipindah ke baris sendiri

```diff
(1) Pengusaha Kena Pajak yang:
a. mempunyai peredaran usaha dalam 1 (satu) tahun buku tidak melebihi jumlah tertentu;
b. melakukan kegiatan usaha tertentu; dan/atau
c. melakukan penyerahan Barang Kena Pajak tertentu dan/atau Jasa Kena Pajak tertentu,
dapat memungut dan menyetorkan Pajak Pertambahan Nilai yang terutang atas penyerahan Barang Kena Pajak dan/atau Jasa Kena Pajak dengan besaran tertentu.
(2) Pajak Masukan atas perolehan Barang Kena Pajak dan/atau Jasa Kena Pajak, impor Barang Kena Pajak, serta pemanfaatan Barang Kena Pajak Tidak Berwujud dan/atau pemanfaatan Jasa Kena Pajak dari luar Daerah Pabean di dalam Daerah Pabean, yang berhubungan dengan penyerahan oleh Pengusaha Kena Pajak sebagaimana dimaksud pada ayat (1) tidak dapat dikreditkan.
```

## Dicek, teks tidak perlu diubah (approve = langsung verified)

- **UU-PPh:8**: UU 36/2008, teks digital: sama kata per kata
- **UU-PPN:3A**: UU 42/2009, teks digital: sama kata per kata
- **PMK-68-2010:1**: PMK 197/2013 (mengubah PMK 68/2010), teks digital: sama kata per kata
- **PMK-68-2010:4**: PMK 197/2013 (mengubah PMK 68/2010), teks digital: sama kata per kata

## Tabel TER (data/ter.json), cocokkan dengan Lampiran PP 58/2023

Dibaca parser dari teks terbilang lampiran (bukan angka OCR). Cek baris per baris dengan PDF lampiran;
kalau ada yang beda, sebut kategori dan nomor barisnya.

### A. TER bulanan kategori A (TK/0, TK/1, K/0)

| No | Penghasilan bruto | Tarif |
|---:|---|---:|
| 1 | s.d. Rp5.400.000 | 0% |
| 2 | di atas Rp5.400.000 s.d. Rp5.650.000 | 0,25% |
| 3 | di atas Rp5.650.000 s.d. Rp5.950.000 | 0,5% |
| 4 | di atas Rp5.950.000 s.d. Rp6.300.000 | 0,75% |
| 5 | di atas Rp6.300.000 s.d. Rp6.750.000 | 1% |
| 6 | di atas Rp6.750.000 s.d. Rp7.500.000 | 1,25% |
| 7 | di atas Rp7.500.000 s.d. Rp8.550.000 | 1,5% |
| 8 | di atas Rp8.550.000 s.d. Rp9.650.000 | 1,75% |
| 9 | di atas Rp9.650.000 s.d. Rp10.050.000 | 2% |
| 10 | di atas Rp10.050.000 s.d. Rp10.350.000 | 2,25% |
| 11 | di atas Rp10.350.000 s.d. Rp10.700.000 | 2,5% |
| 12 | di atas Rp10.700.000 s.d. Rp11.050.000 | 3% |
| 13 | di atas Rp11.050.000 s.d. Rp11.600.000 | 3,5% |
| 14 | di atas Rp11.600.000 s.d. Rp12.500.000 | 4% |
| 15 | di atas Rp12.500.000 s.d. Rp13.750.000 | 5% |
| 16 | di atas Rp13.750.000 s.d. Rp15.100.000 | 6% |
| 17 | di atas Rp15.100.000 s.d. Rp16.950.000 | 7% |
| 18 | di atas Rp16.950.000 s.d. Rp19.750.000 | 8% |
| 19 | di atas Rp19.750.000 s.d. Rp24.150.000 | 9% |
| 20 | di atas Rp24.150.000 s.d. Rp26.450.000 | 10% |
| 21 | di atas Rp26.450.000 s.d. Rp28.000.000 | 11% |
| 22 | di atas Rp28.000.000 s.d. Rp30.050.000 | 12% |
| 23 | di atas Rp30.050.000 s.d. Rp32.400.000 | 13% |
| 24 | di atas Rp32.400.000 s.d. Rp35.400.000 | 14% |
| 25 | di atas Rp35.400.000 s.d. Rp39.100.000 | 15% |
| 26 | di atas Rp39.100.000 s.d. Rp43.850.000 | 16% |
| 27 | di atas Rp43.850.000 s.d. Rp47.800.000 | 17% |
| 28 | di atas Rp47.800.000 s.d. Rp51.400.000 | 18% |
| 29 | di atas Rp51.400.000 s.d. Rp56.300.000 | 19% |
| 30 | di atas Rp56.300.000 s.d. Rp62.200.000 | 20% |
| 31 | di atas Rp62.200.000 s.d. Rp68.600.000 | 21% |
| 32 | di atas Rp68.600.000 s.d. Rp77.500.000 | 22% |
| 33 | di atas Rp77.500.000 s.d. Rp89.000.000 | 23% |
| 34 | di atas Rp89.000.000 s.d. Rp103.000.000 | 24% |
| 35 | di atas Rp103.000.000 s.d. Rp125.000.000 | 25% |
| 36 | di atas Rp125.000.000 s.d. Rp157.000.000 | 26% |
| 37 | di atas Rp157.000.000 s.d. Rp206.000.000 | 27% |
| 38 | di atas Rp206.000.000 s.d. Rp337.000.000 | 28% |
| 39 | di atas Rp337.000.000 s.d. Rp454.000.000 | 29% |
| 40 | di atas Rp454.000.000 s.d. Rp550.000.000 | 30% |
| 41 | di atas Rp550.000.000 s.d. Rp695.000.000 | 31% |
| 42 | di atas Rp695.000.000 s.d. Rp910.000.000 | 32% |
| 43 | di atas Rp910.000.000 s.d. Rp1.400.000.000 | 33% |
| 44 | di atas Rp1.400.000.000 | 34% |

### B. TER bulanan kategori B (TK/2, TK/3, K/1, K/2)

| No | Penghasilan bruto | Tarif |
|---:|---|---:|
| 1 | s.d. Rp6.200.000 | 0% |
| 2 | di atas Rp6.200.000 s.d. Rp6.500.000 | 0,25% |
| 3 | di atas Rp6.500.000 s.d. Rp6.850.000 | 0,5% |
| 4 | di atas Rp6.850.000 s.d. Rp7.300.000 | 0,75% |
| 5 | di atas Rp7.300.000 s.d. Rp9.200.000 | 1% |
| 6 | di atas Rp9.200.000 s.d. Rp10.750.000 | 1,5% |
| 7 | di atas Rp10.750.000 s.d. Rp11.250.000 | 2% |
| 8 | di atas Rp11.250.000 s.d. Rp11.600.000 | 2,5% |
| 9 | di atas Rp11.600.000 s.d. Rp12.600.000 | 3% |
| 10 | di atas Rp12.600.000 s.d. Rp13.600.000 | 4% |
| 11 | di atas Rp13.600.000 s.d. Rp14.950.000 | 5% |
| 12 | di atas Rp14.950.000 s.d. Rp16.400.000 | 6% |
| 13 | di atas Rp16.400.000 s.d. Rp18.450.000 | 7% |
| 14 | di atas Rp18.450.000 s.d. Rp21.850.000 | 8% |
| 15 | di atas Rp21.850.000 s.d. Rp26.000.000 | 9% |
| 16 | di atas Rp26.000.000 s.d. Rp27.700.000 | 10% |
| 17 | di atas Rp27.700.000 s.d. Rp29.350.000 | 11% |
| 18 | di atas Rp29.350.000 s.d. Rp31.450.000 | 12% |
| 19 | di atas Rp31.450.000 s.d. Rp33.950.000 | 13% |
| 20 | di atas Rp33.950.000 s.d. Rp37.100.000 | 14% |
| 21 | di atas Rp37.100.000 s.d. Rp41.100.000 | 15% |
| 22 | di atas Rp41.100.000 s.d. Rp45.800.000 | 16% |
| 23 | di atas Rp45.800.000 s.d. Rp49.500.000 | 17% |
| 24 | di atas Rp49.500.000 s.d. Rp53.800.000 | 18% |
| 25 | di atas Rp53.800.000 s.d. Rp58.500.000 | 19% |
| 26 | di atas Rp58.500.000 s.d. Rp64.000.000 | 20% |
| 27 | di atas Rp64.000.000 s.d. Rp71.000.000 | 21% |
| 28 | di atas Rp71.000.000 s.d. Rp80.000.000 | 22% |
| 29 | di atas Rp80.000.000 s.d. Rp93.000.000 | 23% |
| 30 | di atas Rp93.000.000 s.d. Rp109.000.000 | 24% |
| 31 | di atas Rp109.000.000 s.d. Rp129.000.000 | 25% |
| 32 | di atas Rp129.000.000 s.d. Rp163.000.000 | 26% |
| 33 | di atas Rp163.000.000 s.d. Rp211.000.000 | 27% |
| 34 | di atas Rp211.000.000 s.d. Rp374.000.000 | 28% |
| 35 | di atas Rp374.000.000 s.d. Rp459.000.000 | 29% |
| 36 | di atas Rp459.000.000 s.d. Rp555.000.000 | 30% |
| 37 | di atas Rp555.000.000 s.d. Rp704.000.000 | 31% |
| 38 | di atas Rp704.000.000 s.d. Rp957.000.000 | 32% |
| 39 | di atas Rp957.000.000 s.d. Rp1.405.000.000 | 33% |
| 40 | di atas Rp1.405.000.000 | 34% |

### C. TER bulanan kategori C (K/3)

| No | Penghasilan bruto | Tarif |
|---:|---|---:|
| 1 | s.d. Rp6.600.000 | 0% |
| 2 | di atas Rp6.600.000 s.d. Rp6.950.000 | 0,25% |
| 3 | di atas Rp6.950.000 s.d. Rp7.350.000 | 0,5% |
| 4 | di atas Rp7.350.000 s.d. Rp7.800.000 | 0,75% |
| 5 | di atas Rp7.800.000 s.d. Rp8.850.000 | 1% |
| 6 | di atas Rp8.850.000 s.d. Rp9.800.000 | 1,25% |
| 7 | di atas Rp9.800.000 s.d. Rp10.950.000 | 1,5% |
| 8 | di atas Rp10.950.000 s.d. Rp11.200.000 | 1,75% |
| 9 | di atas Rp11.200.000 s.d. Rp12.050.000 | 2% |
| 10 | di atas Rp12.050.000 s.d. Rp12.950.000 | 3% |
| 11 | di atas Rp12.950.000 s.d. Rp14.150.000 | 4% |
| 12 | di atas Rp14.150.000 s.d. Rp15.550.000 | 5% |
| 13 | di atas Rp15.550.000 s.d. Rp17.050.000 | 6% |
| 14 | di atas Rp17.050.000 s.d. Rp19.500.000 | 7% |
| 15 | di atas Rp19.500.000 s.d. Rp22.700.000 | 8% |
| 16 | di atas Rp22.700.000 s.d. Rp26.600.000 | 9% |
| 17 | di atas Rp26.600.000 s.d. Rp28.100.000 | 10% |
| 18 | di atas Rp28.100.000 s.d. Rp30.100.000 | 11% |
| 19 | di atas Rp30.100.000 s.d. Rp32.600.000 | 12% |
| 20 | di atas Rp32.600.000 s.d. Rp35.400.000 | 13% |
| 21 | di atas Rp35.400.000 s.d. Rp38.900.000 | 14% |
| 22 | di atas Rp38.900.000 s.d. Rp43.000.000 | 15% |
| 23 | di atas Rp43.000.000 s.d. Rp47.400.000 | 16% |
| 24 | di atas Rp47.400.000 s.d. Rp51.200.000 | 17% |
| 25 | di atas Rp51.200.000 s.d. Rp55.800.000 | 18% |
| 26 | di atas Rp55.800.000 s.d. Rp60.400.000 | 19% |
| 27 | di atas Rp60.400.000 s.d. Rp66.700.000 | 20% |
| 28 | di atas Rp66.700.000 s.d. Rp74.500.000 | 21% |
| 29 | di atas Rp74.500.000 s.d. Rp83.200.000 | 22% |
| 30 | di atas Rp83.200.000 s.d. Rp95.600.000 | 23% |
| 31 | di atas Rp95.600.000 s.d. Rp110.000.000 | 24% |
| 32 | di atas Rp110.000.000 s.d. Rp134.000.000 | 25% |
| 33 | di atas Rp134.000.000 s.d. Rp169.000.000 | 26% |
| 34 | di atas Rp169.000.000 s.d. Rp221.000.000 | 27% |
| 35 | di atas Rp221.000.000 s.d. Rp390.000.000 | 28% |
| 36 | di atas Rp390.000.000 s.d. Rp463.000.000 | 29% |
| 37 | di atas Rp463.000.000 s.d. Rp561.000.000 | 30% |
| 38 | di atas Rp561.000.000 s.d. Rp709.000.000 | 31% |
| 39 | di atas Rp709.000.000 s.d. Rp965.000.000 | 32% |
| 40 | di atas Rp965.000.000 s.d. Rp1.419.000.000 | 33% |
| 41 | di atas Rp1.419.000.000 | 34% |

### D. TER harian

| No | Penghasilan bruto | Tarif |
|---:|---|---:|
| 1 | s.d. Rp450.000 | 0% |
| 2 | di atas Rp450.000 s.d. Rp2.500.000 | 0,5% |
