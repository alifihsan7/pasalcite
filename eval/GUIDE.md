# Panduan menulis soal test

Soal test adalah bukti independen bahwa sistem jalan. Ke-39 soal yang ada sekarang ditulis Claude, dan
20 soal dev sudah dipakai berkali-kali waktu membangun sistem. Jadi soal yang lo tulis menjadi satu-satunya
set yang belum pernah dilihat sistem. Test dijalankan **sekali** di akhir, dan angkanya yang masuk README.

## Target

Sekitar 60 soal. Total eval set jadi sekitar 100.

| type | jumlah | isinya |
|---|---|---|
| `factual` | ~20 | satu fakta dari satu pasal: tarif, batas, jangka waktu, siapa yang termasuk |
| `calculation` | ~12 | ada angka yang harus dihitung; tulis langkahnya di `gold_answer` |
| `multi-pasal` | ~14 | butuh 2 pasal atau lebih, misalnya tarif dari satu pasal dan pengecualian dari pasal lain |
| `unanswerable` | ~14 | pertanyaan pajak yang wajar, tapi jawabannya **tidak ada** di 5 peraturan korpus |

Sebagian kecil soal lo akan masuk dev, karena `make eval-split` membagi per tipe supaya proporsi dev dan
test sama. Itu memang disengaja.

## Aturan

1. **Jangan buka soal dev waktu nulis**, dan jangan memparafrasekannya. `make eval-check` memberi
   peringatan kalau soal lo terlalu mirip soal dev.
2. **Tulis seperti user beneran**: freelancer atau pemilik UMKM yang nanya ke teman. Boleh santai, boleh
   salah ketik, boleh pakai istilah sehari-hari ("olshop", "omzet", "CV", "endorse"). Variasikan gayanya.
3. **`gold_answer` harus dari teks pasal**, bukan dari pengetahuan umum atau berita. Kalau pasalnya nggak
   menjawab dengan tegas, jangan dijadikan soal answerable.
4. **Kutip pasal yang memang dibutuhkan** di `gold_citations`, plus ayatnya kalau jelas. Pasal yang cuma
   "nyambung" jangan dikutip, karena akan menurunkan precision secara tidak adil.
5. **Unanswerable**: topik pajak yang masuk akal ditanya freelancer, tapi nggak diatur di korpus.
   - Sekitar sepertiganya buat yang **menjebak**: topiknya dekat dengan isi korpus, tapi detail yang ditanya
     nggak ada. Contohnya tabel tarif TER PPh 21, yang adanya di PP 58/2023, bukan di korpus.
   - Hindari topik yang sudah dipakai: tarif PPN, pajak kendaraan, kripto, bea meterai, pajak restoran.
6. **Calculation**: kalkulator sistem mencakup PPh final 0,5%, PTKP, tarif Pasal 17, dan bunga telat bayar.
   Bikin juga beberapa hitungan di luar itu (misalnya denda telat lapor SPT, angsuran PPh 25, PPh 21 tanpa
   NPWP), supaya ketahuan apakah sistem tetap benar tanpa kalkulator.

## Pasal yang boleh jadi kunci

Hanya pasal `verified=true` yang lolos `make eval-check`. Pasal bertanda * masih menunggu approve di
[REVIEW.md](../data/verification/REVIEW.md).

| pasal_id | isinya |
|---|---|
| `PP-55-2022:56` | PPh final 0,5%; penghasilan yang tidak boleh pakai (pekerjaan bebas: dokter, konsultan, influencer, dll.) |
| `PP-55-2022:57` | siapa yang boleh (orang pribadi, PT perorangan, koperasi), batas Rp4,8 miliar, pengecualian |
| `PP-55-2022:58` | cara menghitung peredaran bruto (tahun sebelumnya, luar negeri, suami-istri) |
| `PP-20-2026:II` | peralihan: masa PPh final yang habis 2024/2025, koperasi, CV/firma, BUMDes |
| `UU-PPh:4` * | objek pajak; penghasilan yang bisa kena PPh final; yang dikecualikan (hibah, warisan, natura, dividen, beasiswa) |
| `UU-PPh:7` | PTKP; omzet sampai Rp500 juta tidak kena PPh untuk orang pribadi |
| `UU-PPh:14` * | norma penghitungan penghasilan neto (NPPN): syarat omzet dan pemberitahuan 3 bulan |
| `UU-PPh:17` | tarif progresif orang pribadi, badan 22%, dividen 10%, pembulatan PKP, bagian tahun pajak |
| `UU-PPh:21` * | siapa yang wajib memotong PPh 21; tarif 20% lebih tinggi tanpa NPWP |
| `UU-PPh:25` * | angsuran PPh bulanan |
| `UU-KUP:2` | NPWP, NIK sebagai NPWP, NPWP jabatan, penghapusan NPWP |
| `UU-KUP:3` * | SPT: kewajiban, batas waktu lapor, perpanjangan |
| `UU-KUP:7` * | denda telat lapor SPT, dan siapa yang dibebaskan dari denda |
| `UU-KUP:9` | jatuh tempo bayar, bunga telat bayar, pelunasan STP |
| `UU-KUP:28` * | pembukuan vs pencatatan; dokumen disimpan 10 tahun |
| `PMK-168-2023:3` | jenis penerima penghasilan yang dipotong PPh 21 (pegawai tetap, bukan pegawai, dll.) |
| `PMK-168-2023:12` * | dasar pemotongan PPh 21: bukan pegawai (50% dari bruto), pegawai tidak tetap, komisaris, dll. |
| `PMK-168-2023:13` | tarif pemotongan PPh 21: TER atau tarif Pasal 17 |

## Format

Tambahkan satu baris per soal di [questions.jsonl](questions.jsonl). Pakai `id` `u001`, `u002`, dst.,
`source` `"user"`, dan `split` `null`.

```json
{"id": "u001", "question": "Gw konsultan IT freelance, dibayar klien lewat transfer. Boleh pakai PPh final 0,5%?", "gold_answer": "Tidak. Konsultan termasuk jasa sehubungan dengan pekerjaan bebas, dan penghasilan orang pribadi dari pekerjaan bebas tidak dikenai PPh final 0,5%.", "gold_citations": [{"pasal_id": "PP-55-2022:56", "ayat": "3"}, {"pasal_id": "PP-55-2022:56", "ayat": "4"}], "type": "factual", "source": "user", "split": null}
{"id": "u002", "question": "Beli tiket konser dikenain pajak hiburan berapa persen?", "gold_answer": "Tidak ada di korpus.", "gold_citations": [], "type": "unanswerable", "source": "user", "split": null}
```

Contoh pertama di atas cuma ilustrasi format. Jangan dipakai sebagai soal.

## Setelah selesai

```
make eval-check    # format, pasal verified, aturan per tipe, kemiripan dengan dev
make eval-split    # bagi soal baru ke dev/test (split lama tidak pernah pindah)
```

Lalu kabari Claude. Test dijalankan sekali untuk semua konfigurasi, dan hasilnya masuk README apa adanya.
