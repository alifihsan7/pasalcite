# Usulan verifikasi batch 4 (dicek Claude terhadap sumber resmi, belum direview)

Batch 1-3 sudah di-approve; isinya ada di git history file ini.

Batch 4 = sisa pasal korpus v2 (UU PPN 4 dan 4A, PP 34/2017, PP 58/2023) plus enam pasal PMK 168/2023 yang
paling sering kepakai freelancer: siapa pemotong (2), siapa yang dikecualikan (4), penghasilan yang dipotong (5, 6, 7)
dan saat terutang (19). Sumber berlaku: UU 42/2009 untuk UU PPN Pasal 4; UU HPP untuk UU PPN Pasal 4A.

Setiap pasal: sumber yang dicek, alasan, lalu diff per kata (`[-lama-]` `{+baru+}`; ganti baris ditampilkan apa adanya).
Kalau setuju, bilang pasal mana yang di-approve; baru setelah itu `verified=true` diisi.

## UU-PPN:4
Dicek: UU 42/2009 hlm. 9, teks digital (pasal ini tidak diubah UU HPP)

- kata sudah sama dengan sumber; hanya spasi ganda setelah nomor ayat/huruf yang dirapikan

```diff
(1) Pajak Pertambahan Nilai dikenakan atas:
a. penyerahan Barang Kena Pajak di dalam Daerah Pabean yang dilakukan oleh pengusaha;
b. impor Barang Kena Pajak;
c. penyerahan Jasa Kena Pajak di dalam Daerah Pabean yang dilakukan oleh pengusaha;
d. pemanfaatan Barang Kena Pajak Tidak Berwujud dari luar Daerah Pabean di dalam Daerah Pabean;
e. pemanfaatan Jasa Kena Pajak dari luar Daerah Pabean di dalam Daerah Pabean;
f. ekspor Barang Kena Pajak Berwujud oleh Pengusaha Kena Pajak;
g. ekspor Barang Kena Pajak Tidak Berwujud oleh Pengusaha Kena Pajak; dan
h. ekspor Jasa Kena Pajak oleh Pengusaha Kena Pajak.
(2) Ketentuan mengenai batasan kegiatan dan jenis Jasa Kena Pajak yang atas ekspornya dikenai Pajak Pertambahan Nilai sebagaimana dimaksud pada ayat (1) huruf h diatur dengan Peraturan Menteri Keuangan.
```

## UU-PPN:4A
Dicek: UU 7/2021 (HPP) hlm. 65-67, scan

- ayat (1) 'Dihapus.' dan ayat (2) tertempel jadi satu: dipisah jadi (1) Dihapus. dan (2) Jenis barang ...
- sisa nomor halaman '2' di akhir huruf m dibuang

```diff
[-(2)-]{+(1)+} Dihapus.
{+(2)+} Jenis barang yang tidak dikenai Pajak Pertambahan Nilai, yakni barang tertentu dalam kelompok barang sebagai berikut:
a. dihapus;
b. dihapus;
c. makanan dan minuman yang disajikan di hotel, restoran, rumah makan, warung, dan sejenisnya, meliputi makanan dan minuman baik yang dikonsumsi di tempat maupun tidak, termasuk makanan dan minuman yang diserahkan oleh usaha jasa boga atau katering, yang merupakan objek pajak daerah dan retribusi daerah sesuai dengan ketentuan peraturan perundang-undangan di bidang pajak daerah dan retribusi daerah; dan
d. uang, emas batangan untuk kepentingan cadangan devisa negara, dan surat berharga.
(3) Jenis jasa yang tidak dikenai Pajak Pertambahan Nilai yakni jasa tertentu dalam kelompok jasa sebagai berikut:
a. dihapus;
b. dihapus;
c. dihapus;
d. dihapus;
e. dihapus;
f. jasa keagamaan;
g. dihapus;
h. jasa kesenian dan hiburan, meliputi semua jenis jasa yang dilakukan oleh pekerja seni dan hiburan yang merupakan objek pajak daerah dan retribusi daerah sesuai dengan ketentuan peraturan perundang-undangan di bidang pajak daerah dan retribusi daerah;
i. dihapus;
j. dihapus;
k. dihapus;
l. jasa perhotelan, meliputi jasa penyewaan kamar dan/atau jasa penyewaan ruangan di hotel yang merupakan objek pajak daerah dan retribusi daerah sesuai dengan ketentuan peraturan perundang-undangan di bidang pajak daerah dan retribusi daerah;
m. jasa yang disediakan oleh pemerintah dalam rangka menjalankan pemerintahan secara umum, meliputi semua jenis jasa sehubungan dengan kegiatan pelayanan yang hanya dapat dilakukan oleh pemerintah sesuai dengan kewenangannya berdasarkan peraturan perundang-undangan dan jasa tersebut tidak dapat disediakan oleh bentuk usaha lain;[-2-]
n. jasa penyediaan tempat parkir, meliputi jasa penyediaan atau penyelenggaraan tempat parkir yang dilakukan oleh pemilik tempat parkir atau pengusaha pengelola tempat parkir kepada pengguna tempat parkir yang merupakan objek pajak daerah dan retribusi daerah sesuai dengan ketentuan peraturan perundang-undangan di bidang pajak daerah dan retribusi daerah;
o. dihapus;
p. dihapus; dan
q. jasa boga atau katering, meliputi semua kegiatan pelayanan penyediaan makanan dan minuman yang merupakan objek pajak daerah dan retribusi daerah sesuai dengan ketentuan peraturan perundang-undangan di bidang pajak daerah dan retribusi daerah.
```

## PP-34-2017:1
Dicek: PP 34/2017 hlm. 2-3, scan

- sampah ganti halaman ('2.', '4. Investor' catchword, '(1) (2\') dibuang
- dan/ atau -> dan/atau

```diff
Dalam Peraturan Pemerintah ini yang dimaksud dengan:
1. Bangunan adalah konstruksi teknik yang ditanam atau dilekatkan secara tetap pada tanah dan/atau perairan.
2. Penyewa adalah orang pribadi atau badan yang menyewa tanah dan/atau Bangunan dari pemilik atau pihak yang menyewakan tanah [-dan/ atau-]{+dan/atau+} Bangunan.
3. Bangun Guna Serah adalah bentuk perjanjian kerja sama yang dilakukan antara pemegang hak atas tanah dan investor, yang menyatakan bahwa pemegang hak atas tanah memberikan hak kepada investor untuk mendirikan Bangunan selama masa perjanjian dan mengalihkan kepemilikan Bangunan tersebut kepada pemegang hak atas tanah setelah investor mengoperasikan Bangunan tersebut atau sebelum investor mengoperasikannya.[-2.
4. Investor
(1) (2\-]
4. Investor adalah orang pribadi atau badan yang diberikan hak untuk mendirikan suatu Bangunan dan menggunakan atau mengusahakan Bangunan berdasarkan perjanjian Bangun Guna Serah selama masa perjanjian Bangun Guna Serah.
```

## PP-34-2017:5
Dicek: PP 34/2017 hlm. 5-7, scan

- baris sampah 'a. Penghasilan REPU ...' (catchword + kop) dibuang
- angka 2 punya huruf a dan b yang tertempel: dipisah ke baris sendiri

```diff
Pada saat Peraturan Pemerintah ini mulai berlaku:
1. Atas penghasilan yang diterima atau diperoleh dalam rangka kontrak atau perjanjian persewaan Bangunan selain rumah, rumah susun, apartemen, kondominium, gedung perkantoran, rumah kantor, toko, rumah toko, gudang dan industri, sebagaimana dimaksud dalam Peraturan Pemerintah Nomor 29 Tahun 1996 tentang Pembayaran Pajak Penghasilan atas Penghasilan dari Persewaan Tanah dan/atau Bangunan sebagai berikut:[-a. Penghasilan REPU J'T'it',35f;*.r,o-]
a. Penghasilan atas pelaksanaan sewa yang telah dimulai sebelum berlakunya Peraturan Pemerintah ini, dikenai Pajak Penghasilan berdasarkan Pasal 17 Undang-Undang Nomor 7 Tahun 1983 tentang Pajak Penghasilan sebagaimana telah beberapa kali diubah terakhir dengan Undang-Undang Nomor 36 Tahun 2008 tentang Perubahan Keempat atas Undang-Undang Nomor 7 Tahun 1983 tentang Pajak Penghasilan sampai dengan berakhirnya jangka waktu sewa sesuai perjanjian sewa tersebut;
b. Penghasilan atas pelaksanaan sewa yang mulai dilaksanakan setelah berlakunya Peraturan Pemerintah ini dan pembayaran atas sewa dilakukan sebelum berlakunya Peraturan Pemerintah ini, dikenai Pajak Penghasilan berdasarkan Pasal 17 Undang-Undang Nomor 7 Tahun 1983 tentang Pajak Penghasilan sebagaimana telah beberapa kali diubah terakhir dengan Undang-Undang Nomor 36 Tahun 2008 tentang Perubahan Keempat atas Undang-Undang Nomor 7 Tahun 1983 tentang Pajak Penghasilan selama masa sewa secara proporsional dengan nilai sewa yang telah dibayar dimulai sejak awal pelaksanaan kontrak atau perjanjian sewa tersebut; dan
c. Penghasilan sebagaimana dimaksud dalam huruf a dan huruf b yang diterima atau diperoleh dari Penyewa yang bertindak atau ditunjuk sebagai pemotong pajak, dikenai pemotongan Pajak Penghasilan berdasarkan Pasal 23 Undang-Undang Nomor 7 Tahun 1983 tentang Pajak Penghasilan sebagaimana telah beberapa kali diubah terakhir dengan Undang-Undang Nomor 36 Tahun 2008 tentang Perubahan Keempat atas Undang-Undang Nomor 7 Tahun 1983 tentang Pajak Penghasilan.
2. Atas penghasilan yang diterima atau diperoleh dalam rangka perjanjian Bangun Guna Serah yang sudah dimulai sebelum berlakunya Peraturan Pemerintah ini dan perjanjiannya berakhir setelah berlakunya Peraturan Pemerintah ini sebagai berikut:
{+a.+} Penghasilan atas pembayaran berkala sebagaimana dimaksud dalam Pasal 2 ayat (2) huruf a dan penghasilan lain sebagaimana dimaksud dalam Pasal 2 ayat (2) huruf d, yang diterima atau diperoleh selama masa perjanjian Bangun Guna Serah, dikenai Pajak Penghasilan sesuai dengan ketentuan peraturan perundang-undangan di bidang pajak penghasilan mengenai transaksi Bangun Guna Serah; dan
{+b.+} Penghasilan dalam bentuk Bangunan sebagaimana dimaksud dalam Pasal 2 ayat (2) huruf b dan huruf c yang diterima atau seharusnya diterima pemegang hak atas tanah dari Investor dalam perjanjian Bangun Guna Serah setelah berlakunya Peraturan Pemerintah ini, dikenai Pajak Penghasilan sesuai dengan Peraturan Pemerintah ini.
```

## PP-34-2017:7
Dicek: PP 34/2017 hlm. 7, scan

- sampah setelah '2 Januari 2018.' (catchword 'Agar' + kop) dibuang

```diff
Peraturan Pemerintah ini mulai berlaku pada tanggal 2 Januari 2018.[-b. Agar R E P u J.Tnt t,',?Sf; * . r, o-]
```

## PP-58-2023:1
Dicek: PP 58/2023 hlm. 3, scan

- OCR: '2O2l' -> '2021'

```diff
Dalam Peraturan Pemerintah ini, yang dimaksud dengan:
1. Undang-Undang Pajak Penghasilan adalah Undang-Undang Nomor 7 Tahun 1983 tentang Pajak Penghasilan sebagaimana telah beberapa kali diubah terakhir dengan Undang-Undang Nomor 7 Tahun [-2O2l-]{+2021+} tentang Harmonisasi Peraturan Perpajakan.
2. Pajak Penghasilan Pasal 21 adalah pajak atas penghasilan sehubungan dengan pekerjaan, jasa, atau kegiatan dengan nama dan dalam bentuk apa pun yang diterima atau diperoleh Wajib Pajak orang pribadi dalam negeri sebagaimana diatur dalam Pasal 21 Undang-Undang Pajak Penghasilan.
3. Penghasilan Tidak Kena Pajak adalah batasan penghasilan Wajib Pajak orang pribadi yang tidak dikenai pajak sesuai dengan ketentuan peraturan perundang-undangan di bidang perpajakan.
```

## PMK-168-2023:2
Dicek: PMK 168/2023 hlm. 5-6, scan

- nomor ayat (1), (2), (3) yang hilang dipulihkan
- OCR: clan -> dan (2x); dan/ atau -> dan/atau
- butir a) dan b) ke baris sendiri; penutup 'yang telah ditetapkan oleh Menteri; dan' (milik huruf b) ke baris sendiri

```diff
{+(1)+} Pemotongan Pajak Penghasilan Pasal 21 [-dan/ atau-]{+dan/atau+} Pajak Penghasilan Pasal 26 Sehubungan dengan Pekerjaan, Jasa, atau Kegiatan wajib dilakukan oleh Pemotong Pajak.
{+(2)+} Pemotong Pajak sebagaimana dimaksud pada ayat (1) terdiri atas:
a. pemberi kerja yaitu orang pribadi [-clan-]{+dan+} Badan, baik merupakan pusat maupun cabang, perwakilan atau unit, yang membayar gaji, upah, honorarium, tunjangan, dan pembayaran lain dengan nama [-clan-]{+dan+} dalam bentuk apa pun, termasuk imbalan dalam bentuk natura dan/atau kenikmatan, sebagai imbalan sehubungan dengan pekerjaan;
b. Instansi Pemerintah, termasuk lembaga pemerintah nonkementerian, kesekretariatan lembaga negara, kesekretariatan lembaga nonstruktural, dan perwakilan Republik Indonesia di luar negeri, yang membayarkan gaji, upah, honorarium, tunjangan, dan pembayaran lain dengan nama dan dalam bentuk apa pun sehubungan dengan pekerjaan, jasa, atau kegiatan;
c. dana pensiun, badan penyelenggara jaminan sosial tenaga kerja, dan badan-badan lain yang membayar uang pensiun, tunjangan hari tua, jaminan hari tua, [-dan/ atau-]{+dan/atau+} pembayaran lain dengan nama apa pun yang terkait dengan program pensiun, yang pendiriannya sesuai dengan ketentuan peraturan perundang-undangan;
d. orang pribadi dan Badan, yang membayar honorarium atau pembayaran lain sebagai imbalan sehubungan dengan jasa yang dilakukan oleh orang pribadi, termasuk jasa tenaga ahli yang melakukan Pekerjaan Bebas dan bertindak untuk dan atas namanya sendiri, bukan untuk dan atas nama persekutuannya; dan
e. Penyelenggara Kegiatan, termasuk Badan, Instansi Pemerintah, organisasi yang bersifat nasional dan internasional, perkumpulan, orang pribadi serta lembaga lainnya yang menyelenggarakan kegiatan, yang membayar honorarium, hadiah, atau penghargaan dalam bentuk apa pun berkenaan dengan suatu kegiatan.
{+(3)+} Tidak termasuk sebagai pemberi kerja yang mempunyai kewajiban untuk melakukan pemotongan pajak sebagaimana dimaksud pada ayat (2) huruf a, meliputi:
a. kantor perwakilan negara asing;
b. organisasi internasional:
1. sebagaimana dimaksud dalam Pasal 3 ayat (1) huruf c Undang-Undang Pajak Penghasilan dengan syarat:
a) Indonesia menjadi anggota organisasi tersebut; dan
b) tidak menjalankan usaha atau kegiatan lain untuk memperoleh penghasilan dari Indonesia selain memberikan pinjaman kepada pemerintah yang dananya berasal dari iuran para anggota; dan
2. yang diatur khusus berdasarkan perjanjian internasional sebagaimana dimaksud dalam peraturan Menteri yang mengatur mengenai pelaksanaan perlakuan pajak penghasilan yang didasarkan pada ketentuan dalam perjanjian internasional,
yang telah ditetapkan oleh Menteri; dan
c. orang pribadi yang:
1. tidak melakukan kegiatan usaha atau Pekerjaan Bebas; atau
2. melakukan kegiatan usaha atau Pekerjaan Bebas dan mempekerjakan orang pribadi yang:
a) semata-mata melakukan pekerjaan rumah tangga; atau
b) melakukan pekerjaan atau jasa yang tidak terkait dengan kegiatan usaha atau Pekerjaan Bebas pemberi kerja.
```

## PMK-168-2023:5
Dicek: PMK 168/2023 hlm. 8-9, scan

- nomor ayat (1) dan (2) yang hilang dipulihkan; huruf f yang hilang dipulihkan (ke baris sendiri)
- OCR: 'Be bas' -> Bebas, 'im balan' -> imbalan, '( overtime)' -> (overtime), 'a tau' -> atau, dan/ atau -> dan/atau
- 'Undang- Undang' (tanda hubung lunak) -> Undang-Undang; 'ayat (1)' yang terpotong baris disambung

```diff
{+(1)+} Penghasilan yang dipotong Pajak Penghasilan Pasal 21 [-dan/ atau-]{+dan/atau+} Pajak Penghasilan Pasal 26 Sehubungan dengan Pekerjaan, Jasa, atau Kegiatan, terdiri atas:
a. penghasilan yang diterima atau diperoleh Pegawai Tetap, baik yang bersifat teratur maupun tidak teratur;
b. penghasilan yang diterima atau diperoleh Pensiunan secara teratur berupa uang pensiun atau penghasilan sejenisnya;
c. imbalan kepada anggota dewan komisaris atau anggota dewan pengawas yang diterima atau diperoleh secara tidak teratur;
d. penghasilan Pegawai Tidak Tetap, yang dapat berupa:
1. upah harian;
2. upah mingguan;
3. upah satuan;
4. upah borongan; dan
5. upah yang diterima atau diperoleh secara bulanan;
e. imbalan kepada Bukan Pegawai sebagai imbalan sehubungan dengan Pekerjaan [-Be bas-]{+Bebas+} atau jasa yang dilakukan, yang dapat berupa:
1. honorarium;
2. komisi;
3. fee; dan
4. [-im balan-]{+imbalan+} sejenis;
{+f.+} imbalan kepada Peserta Kegiatan, yang dapat berupa:
1. uang saku;
2. uang representasi;
3. uang rapat;
4. honorarium;
5. hadiah atau penghargaan; dan
6. imbalan sejenis;
g. uang manfaat pensiun atau penghasilan sejenisnya yang diambil sebagian oleh peserta program pensiun yang masih berstatus sebagai Pegawai; dan
h. penghasilan atau imbalan yang diterima atau diperoleh Mantan Pegawai, yang dapat berupa:
1. jasa produksi;
2. tantiem;
3. gratifikasi sebagaimana diatur dalam [-Undang­ Undang-]{+Undang-Undang+} Pajak Penghasilan;
4. bonus; dan
5. imbalan lain yang bersifat tidak teratur.
{+(2)+} Penghasilan sebagaimana dimaksud pada ayat (1) dapat diberikan dengan nama dan dalam bentuk apa pun, termasuk penerimaan dalam bentuk natura [-dan/ atau-]{+dan/atau+} kenikmatan.
(3) Penghasilan yang diterima atau diperoleh Pegawai Tetap, baik yang bersifat teratur maupun tidak teratur sebagaimana dimaksud pada ayat (1) huruf a, dapat berupa:
a. seluruh gaji, segala jenis tunjangan dan penghasilan teratur lainnya, termasuk uang lembur [-( overtime)-]{+(overtime)+} dan penghasilan sejenisnya;
b. bonus, tunjangan hari raya, jasa produksi, tantiem, gratifikasi, premi, dan penghasilan lain yang sifatnya tidak teratur;
c. imbalan sehubungan dengan kegiatan yang diselenggarakan oleh pemberi kerja;
d. pembayaran iuran jaminan kecelakaan kerja dan iuran jaminan kematian kepada badan penyelenggara jaminan sosial ketenagakerjaan, yang dibayarkan oleh pemberi kerja;
e. pembayaran iuran jaminan pemeliharaan kesehatan kepada badan penyelenggara jaminan sosial kesehatan yang dibayarkan oleh pemberi kerja; dan
f. pembayaran premi asuransi kesehatan, asuransi kecelakaan kerja, asuransi jiwa, asuransi dwiguna, dan asuransi beasiswa yang dibayarkan oleh pemberi kerja.
(4) Dalam hal penghasilan sebagaimana dimaksud pada ayat (1) diterima [-a tau-]{+atau+} diperoleh dalam mata uang asing, penghitungan Pajak Penghasilan Pasal 21 dan/atau Pajak Penghasilan Pasal 26 Sehubungan dengan Pekerjaan, Jasa, atau Kegiatan didasarkan pada nilai tukar (kurs) yang ditetapkan oleh Menteri yang berlaku pada saat pembayaran penghasilan atau pada saat terutangnya penghasilan, sesuai dengan peristiwa yang terjadi terlebih dahulu.
```

## PMK-168-2023:7
Dicek: PMK 168/2023 hlm. 9-10, scan

- 'pihak- pihak' dan 'Undang- Undang' (tanda hubung lunak) dirapikan
- OCR: 'hurufl' -> 'huruf l'

```diff
Penghasilan yang dipotong Pajak Penghasilan Pasal 21 sebagaimana dimaksud dalam Pasal 6 ayat (1), tidak termasuk:
a. pembayaran manfaat atau santunan asuransi dari perusahaan asuransi sehubungan dengan asuransi kesehatan, asuransi kecelakaan, asuransi jiwa, asuransi dwiguna, dan asuransi beasiswa;
b. penggantian atau imbalan sehubungan dengan pekerjaan atau jasa yang diterima atau diperoleh dalam bentuk natura dan/atau kenikmatan yang dikecualikan sebagai objek pajak penghasilan sebagaimana dimaksud dalam ketentuan peraturan perundang-undangan di bidang pajak penghasilan;
c. iuran terkait program pensiun dan hari tua yang dibayarkan kepada dana pensiun yang pendiriannya telah disahkan oleh Menteri atau telah mendapatkan izin dari Otoritas Jasa Keuangan, badan penyelenggara jaminan sosial tenaga kerja, atau badan penyelenggara tunjangan hari tua yang pendiriannya sesuai dengan ketentuan peraturan perundang-undangan, yang dibayar oleh pemberi kerja;
d. bantuan, sumbangan, zakat, infak, sedekah, dan sumbangan keagamaan yang sifatnya wajib bagi pemeluk agama yang diakui di Indonesia yang diterima oleh orang pribadi yang berhak, sepanjang tidak ada hubungan dengan usaha atau pekerjaan di antara pihak-pihak yang bersangkutan;
e. harta hibahan yang diterima oleh keluarga sedarah dalam garis keturunan lurus satu derajat atau orang pribadi yang menjalankan usaha mikro dan kecil, sepanjang tidak ada hubungan dengan usaha atau pekerjaan di antara [-pihak­ pihak-]{+pihak-pihak+} yang bersangkutan;
f. beasiswa yang memenuhi persyaratan tertentu sebagaimana diatur dalam Pasal 4 ayat (3) [-hurufl-]{+huruf+} [-Undang­-]{+l+} [-Undang-]{+Undang-Undang+} Pajak Penghasilan;
g. bagian laba yang diberikan kepada anggota persekutuan, firma, atau perseroan komanditer yang modalnya tidak terbagi atas saham; dan
h. pajak penghasilan yang ditanggung oleh pemerintah.
```

## PMK-168-2023:19
Dicek: PMK 168/2023 hlm. 20, scan

- OCR: 'dan/ atau', 'dan/ a tau' -> dan/atau

```diff
(1) Saat terutang Pajak Penghasilan Pasal 21 dan/atau Pajak Penghasilan Pasal 26 Sehubungan dengan Pekerjaan, Jasa, atau Kegiatan bagi penerima penghasilan yaitu pada saat terjadinya:
a. pembayaran atau terutangnya penghasilan yang bersangkutan, sesuai dengan peristiwa yang terjadi lebih dahulu;
b. pengalihan atau terutangnya penghasilan yang bersangkutan, sesuai dengan peristiwa yang terjadi lebih dahulu untuk penggantian atau imbalan dalam bentuk natura; atau
c. penyerahan hak atau bagian hak atas pemanfaatan suatu fasilitas [-dan/ atau-]{+dan/atau+} pelayanan oleh pemberi untuk penggantian atau imbalan dalam bentuk kenikmatan.
(2) Pemotongan Pajak Penghasilan Pasal 21 [-dan/ atau-]{+dan/atau+} Pajak Penghasilan Pasal 26 Sehubungan dengan Pekerjaan, Jasa, atau Kegiatan oleh Pemotong Pajak dilakukan untuk setiap Masa Pajak.
(3) Pemotongan untuk setiap Masa Pajak sebagaimana dimaksud pada ayat (2) dilakukan paling lambat akhir bulan saat terutang sebagaimana dimaksud pada ayat (1).
(4) Pemotongan atas penggantian atau imbalan dalam bentuk natura [-dan/ a tau-]{+dan/atau+} kenikmatan dilakukan sesuai dengan ketentuan dalam peraturan Menteri mengenai perlakuan pajak penghasilan atas penggantian atau imbalan sehubungan dengan pekerjaan atau jasa yang diterima atau diperoleh dalam bentuk natura [-dan/ atau-]{+dan/atau+} kenikmatan.
```

## Dicek, teks tidak perlu diubah (approve = langsung verified)

- **PP-34-2017:6**: PP 34/2017 hlm. 7, scan: sama kata per kata
- **PP-58-2023:3**: PP 58/2023 hlm. 5, scan: sama kata per kata
- **PP-58-2023:4**: PP 58/2023 hlm. 5, scan: sama kata per kata
- **PMK-168-2023:4**: PMK 168/2023 hlm. 7, scan: sama kata per kata
- **PMK-168-2023:6**: PMK 168/2023 hlm. 9, scan: sama kata per kata
