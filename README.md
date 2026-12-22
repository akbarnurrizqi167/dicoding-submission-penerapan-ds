Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech

Business Understanding
Jaya Jaya Institut adalah sebuah institusi pendidikan tinggi yang menghadapi tantangan besar berupa tingginya tingkat mahasiswa yang mengalami dropout (putus kuliah). Hal ini berdampak negatif pada reputasi institusi serta efisiensi operasional akademik.

Permasalahan Bisnis
- Tingginya jumlah mahasiswa yang gagal menyelesaikan studi tepat waktu atau memutuskan keluar (dropout).
- Kurangnya sistem deteksi dini bagi institusi untuk mengenali mahasiswa berisiko tinggi sejak semester awal.

Cakupan Proyek
- Melakukan analisis eksploratif (EDA) terhadap data historis mahasiswa Jaya Jaya Institut.
- Membangun model machine learning prediktif dengan menyaring hanya mahasiswa berstatus Dropout dan Graduate (memisahkan mahasiswa Enrolled untuk prediksi masa depan).
- Membangun dashboard analitik interaktif untuk memonitor faktor-faktor risiko.
- Menyediakan prototype aplikasi web (Streamlit) yang siap digunakan oleh tim akademik.
- Memberikan rekomendasi action items strategis.

Persiapan

Sumber data: Dataset historis akademik mahasiswa Jaya Jaya Institut (data.csv dengan delimiter ';').

Setup environment:
```bash
pip install -r requirements.txt
```

Business Dashboard
Dashboard interaktif telah dibangun menggunakan Tableau Public untuk memonitor tingkat dropout berdasarkan status pembayaran, kemajuan semester 1, dan program studi.
- Tautan Dashboard: https://public.tableau.com/views/Jaya_Jaya_Institut_Dropout_Monitoring/JayaJayaInstitutPemantauanDropout?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link

Menjalankan Sistem Machine Learning
Model machine learning dilatih menggunakan data terfilter (Dropout vs Graduate) dan disimpan dalam berkas model/dropout.joblib. Prototype web interaktif dikembangkan menggunakan Streamlit (app.py).

Cara menjalankan secara lokal:
```bash
streamlit run app.py
```
- Link Streamlit Cloud: *(Tautan Streamlit Community Cloud Anda)*

Conclusion
1. Pemodelan biner antara Dropout dan Graduate menghasilkan model klasifikasi yang valid dan akurat (akurasi ~92%).
2. Faktor akademik semester 1 dan status tunggakan finansial (Tuition fees up to date) adalah prediktor utama mahasiswa mengalami dropout.

Rekomendasi Action Items
- Program Intervensi Dini Akademik: Memberikan bimbingan belajar khusus atau konseling bagi mahasiswa yang menunjukkan performa rendah pada akhir semester 1.
- Kebijakan Keringanan & Reminder Finansial: Mengadakan sistem pengingat otomatis dan opsi restrukturisasi pembayaran bagi mahasiswa yang memiliki tunggakan uang kuliah.
- Fokus Alokasi Sumber Daya Program Studi: Melakukan audit kurikulum dan penguatan dukungan akademik secara intensif pada program studi dengan tingkat dropout tertinggi.
