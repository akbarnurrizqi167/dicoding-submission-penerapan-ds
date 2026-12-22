# Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech

## Business Understanding

Jaya Jaya Institut merupakan institusi pendidikan tinggi yang menghadapi permasalahan serius berupa tingginya jumlah mahasiswa yang mengalami *dropout* (putus kuliah sebelum lulus). Tingginya angka dropout berdampak negatif pada reputasi institusi, efisiensi pembiayaan, dan capaian kelulusan. Oleh karena itu, institusi membutuhkan solusi berbasis data untuk memahami faktor-faktor penyebab dropout, memantau performa mahasiswa, serta mendeteksi mahasiswa berisiko dropout sedini mungkin agar dapat diberikan pendampingan yang tepat.

### Permasalahan Bisnis

1. Banyak mahasiswa Jaya Jaya Institut yang berhenti studi (*dropout*) sebelum menyelesaikan pendidikannya.
2. Institusi belum memiliki sistem deteksi dini untuk mengenali mahasiswa berisiko dropout, terutama berdasarkan data yang tersedia pada saat pendaftaran dan semester awal.
3. Institusi belum memiliki dashboard pemantauan yang memudahkan pengambilan keputusan mengenai faktor-faktor utama yang berkaitan dengan dropout mahasiswa.

### Cakupan Proyek

1. Melakukan analisis data eksploratif (EDA) terhadap data historis mahasiswa Jaya Jaya Institut untuk menemukan faktor yang berkaitan dengan status dropout.
2. Membangun model machine learning klasifikasi biner untuk memprediksi potensi dropout mahasiswa. Pelatihan model hanya menggunakan mahasiswa berstatus **Dropout** dan **Graduate**, sedangkan mahasiswa berstatus **Enrolled** dipisahkan dan tidak digunakan dalam pelatihan karena status akhirnya belum diketahui.
3. Membangun dashboard interaktif untuk memantau tingkat dropout berdasarkan faktor-faktor penting (kemajuan semester 1, status pembayaran, beasiswa, program studi, dan atribut lainnya).
4. Membangun prototipe solusi machine learning berbasis Streamlit yang siap digunakan oleh tim akademik.
5. Menyusun rekomendasi *action items* bagi manajemen Jaya Jaya Institut.

### Persiapan

Sumber data: Dataset historis akademik mahasiswa Jaya Jaya Institut (`data/data.csv`, delimiter `;`) berisi 4.424 baris dan 37 kolom. Kolom target adalah `Status` dengan tiga nilai: `Dropout` (1.421), `Graduate` (2.209), dan `Enrolled` (794).

Setup environment:

```bash
pip install -r requirements.txt
```

Library utama yang digunakan: `pandas`, `numpy`, `scikit-learn`, `joblib`, dan `streamlit`. Untuk menjalankan notebook secara lengkap, tambahkan `matplotlib`, `seaborn`, dan `jupyter` pada environment lokal Anda.

## Business Dashboard

Dashboard interaktif dibuat menggunakan **Tableau Public** untuk membantu Jaya Jaya Institut memahami data dan memonitor performa mahasiswa. Dashboard menampilkan visualisasi faktor-faktor utama yang berkaitan dengan dropout dalam bentuk persentase (%), yaitu:

1. **Distribusi Status Mahasiswa** (jumlah Dropout, Enrolled, dan Graduate).
2. **Kemajuan Semester 1** (proporsi dropout berdasarkan kelompok persentase kelulusan unit semester 1).
3. **Status Pembayaran Uang Kuliah** (proporsi dropout mahasiswa lunas vs belum lunas).
4. **Prioritas Per Program Studi** (proporsi dropout per program studi diurutkan dari yang tertinggi).
5. Faktor tambahan: jenis kelamin, penerima beasiswa, dan tunggakan biaya.

Link Dashboard: https://public.tableau.com/views/Jaya_Jaya_Institut_Dropout_Monitoring/JayaJayaInstitutPemantauanDropout?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link

## Menjalankan Sistem Machine Learning

Prototipe sistem machine learning dibangun menggunakan Streamlit dan memuat model yang telah dilatih pada notebook (`model/dropout.joblib`). Model tersebut dilatih hanya pada 3.630 mahasiswa berstatus Dropout dan Graduate dengan target biner `1 = Dropout` dan `0 = Graduate`.

Cara menjalankan prototipe secara lokal:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Setelah dijalankan, buka browser pada alamat `http://localhost:8501`, isi data pendaftaran mahasiswa, lalu klik tombol **Hitung skor risiko** untuk memperoleh skor risiko dropout dan status peninjauan.

Link Prototype Streamlit Community Cloud: https://dicoding-submission-penerapan-ds-akbarrizqi167.streamlit.app

## Conclusion

1. **Target pemodelan yang valid:** Dengan mengecualikan mahasiswa berstatus `Enrolled` dan membentuk target biner `1 = Dropout` dan `0 = Graduate`, model menjadi lebih valid karena tidak mencampur mahasiswa yang belum memiliki status akhir dengan lulusan.
2. **Faktor utama dropout:**
   - **Kelulusan semester 1:** Mahasiswa dengan 0% unit disetujui pada semester 1 memiliki rata-rata proporsi dropout 91,64%, sedangkan mahasiswa dengan 100% unit disetujui hanya 8,74%. Kelompok >0–<50% mencapai 72,90%.
   - **Status pembayaran uang kuliah:** Mahasiswa yang belum lunas memiliki proporsi dropout 86,55%, jauh lebih tinggi dibanding mahasiswa yang lunas (24,74%).
   - **Penerima beasiswa:** Mahasiswa non-penerima beasiswa memiliki proporsi dropout 38,71%, sedangkan penerima beasiswa 12,19%.
   - **Program studi:** Program studi kode 33 (66,67%), 9130 (55,32%), dan 9119 (54,12%) memiliki proporsi dropout tertinggi.
3. **Performa model:** Random Forest yang dilatih menggunakan fitur pendaftaran (mode aplikasi, program studi, kualifikasi sebelumnya, urutan pilihan, nilai kualifikasi, nilai masuk) menghasilkan Average Precision 0,6816, Precision 51,19%, Recall 83,10%, F1 63,36%, dan Accuracy 62,40% pada ambang optimal 0,30. Model berperan sebagai alat skrining awal untuk memprioritaskan pendampingan, bukan untuk menolak pendaftaran.

### Rekomendasi Action Items

- **Program intervensi akademik dini:** Memberikan bimbingan belajar, konseling, atau kelas remedial bagi mahasiswa dengan capaian semester 1 rendah (terutama yang belum menyetujui unit kuliah).
- **Kebijakan pembayaran yang fleksibel:** Menyediakan sistem pengingat otomatis serta opsi cicilan/keringanan bagi mahasiswa dengan tunggakan uang kuliah agar tidak berhenti studi karena kendala finansial.
- **Prioritas program studi:** Melakukan evaluasi kurikulum dan penguatan dukungan akademik pada program studi dengan proporsi dropout tertinggi (kode 33, 9130, 9119, dan 9991).
- **Pemanfaatan skor risiko untuk pendampingan:** Menggunakan skor risiko dari prototipe Streamlit sebagai dasar penawaran sesi bimbingan akademik secara proaktif, bukan sebagai dasar penolakan pendaftaran atau sanksi.
- **Pemantauan berkelanjutan:** Memperbarui dashboard secara berkala dan memvalidasi ulang model dengan kohort mahasiswa terbaru.
