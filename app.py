from pathlib import Path

import joblib
import pandas as pd
import streamlit as st


MODEL_FILE = Path(__file__).resolve().parent / 'model' / 'dropout.joblib'
COURSES = {
    33: 'Biofuel Production Technologies', 171: 'Animation and Multimedia Design',
    8014: 'Social Service (Evening)', 9003: 'Agronomy', 9070: 'Communication Design',
    9085: 'Veterinary Nursing', 9119: 'Informatics Engineering', 9130: 'Equinculture',
    9147: 'Management', 9238: 'Social Service', 9254: 'Tourism', 9500: 'Nursing',
    9556: 'Oral Hygiene', 9670: 'Advertising and Marketing Management',
    9773: 'Journalism and Communication', 9853: 'Basic Education', 9991: 'Management (Evening)',
}
MODES = {
    1: 'Jalur umum, gelombang 1', 2: 'Ordinance 612/93', 5: 'Jalur Azores',
    7: 'Pemegang pendidikan tinggi lainnya', 10: 'Ordinance 854-B/99',
    15: 'Mahasiswa internasional (sarjana)', 16: 'Jalur Madeira',
    17: 'Jalur umum, gelombang 2', 18: 'Jalur umum, gelombang 3',
    26: 'Ordinance 533-A/99 b2: rencana berbeda', 27: 'Ordinance 533-A/99 b3: institusi lain',
    39: 'Jalur usia di atas 23 tahun', 42: 'Transfer', 43: 'Pindah program studi',
    44: 'Diploma spesialisasi teknologi', 51: 'Pindah institusi/program studi',
    53: 'Diploma siklus pendek', 57: 'Pindah institusi/program (internasional)',
}
QUALIFICATIONS = {
    1: 'Pendidikan menengah', 2: 'Pendidikan tinggi – bachelor', 3: 'Pendidikan tinggi – degree',
    4: 'Pendidikan tinggi – magister', 5: 'Pendidikan tinggi – doktor', 6: 'Pernah mengikuti pendidikan tinggi',
    9: 'Kelas 12 belum selesai', 10: 'Kelas 11 belum selesai', 12: 'Kelas 11 lainnya',
    14: 'Kelas 10', 15: 'Kelas 10 belum selesai', 19: 'Pendidikan dasar siklus 3',
    38: 'Pendidikan dasar siklus 2', 39: 'Spesialisasi teknologi', 40: 'Degree (siklus 1)',
    42: 'Program teknik profesional', 43: 'Magister (siklus 2)',
}
EXAMPLE_A = {'Application_mode': 1, 'Course': 9500,
             'Previous_qualification': 1, 'Application_order': 1,
             'Previous_qualification_grade': 161.0, 'Admission_grade': 165.0}
EXAMPLE_B = {'Application_mode': 39, 'Course': 9991,
             'Previous_qualification': 1, 'Application_order': 4,
             'Previous_qualification_grade': 111.0, 'Admission_grade': 102.0}


@st.cache_resource
def load_model():
    # Muat hanya artefak lokal yang dibuat notebook proyek, bukan unggahan pengguna.
    return joblib.load(MODEL_FILE)


def fill_example(example):
    st.session_state.update(example)
    st.session_state.pop('last_result', None)
    st.session_state.pop('invalid_result', None)


def id_number(value, digits=3):
    return f'{value:.{digits}f}'.replace('.', ',')


def category(label, options, key, allowed):
    return st.selectbox(label, allowed[key], format_func=lambda k: f'{options[k]} [{k}]', key=key)


def main():
    st.set_page_config(page_title='Skrining saat daftar | Jaya Jaya Institut', page_icon='📘', layout='centered')
    st.markdown('''
    <style>
        .intake-banner {background:#15334A; color:#F5F8FA; padding:1.35rem 1.5rem;
                        border-left:.4rem solid #56B8A5; border-radius:.4rem;}
        .intake-banner h1 {color:#F5F8FA; font-family:Georgia, serif; font-size:clamp(1.65rem, 5vw, 2.65rem);
                           line-height:1.12; padding:.25rem 0 .55rem; margin:0;}
        .intake-banner p {margin:0; max-width:60ch;}
        .intake-banner .institute {color:#B6E7DE; font-weight:600; margin-bottom:.2rem;}
    </style>
    <div class="intake-banner">
        <p class="institute">Jaya Jaya Institut</p>
        <h1>Skrining risiko saat daftar</h1>
        <p>Gunakan data pendaftaran untuk memprioritaskan tawaran bimbingan akademik.</p>
    </div>
    ''', unsafe_allow_html=True)
    st.caption('Prototipe publik: gunakan data fiktif. Jangan masukkan nama, NIM, atau data mahasiswa nyata.')

    if not MODEL_FILE.is_file():
        st.error('Model belum tersedia. Jalankan notebook.ipynb untuk membuat model/dropout.joblib.')
        st.stop()
    bundle = load_model()
    pipeline = bundle['pipeline']
    threshold = bundle['threshold']
    allowed = bundle['allowed_inputs']

    st.subheader('Data pendaftaran')
    st.caption('Isi formulir secara manual atau mulai dari salah satu contoh fiktif.')
    a, b = st.columns(2)
    a.button('Contoh A', on_click=fill_example, args=(EXAMPLE_A,))
    b.button('Contoh B', on_click=fill_example, args=(EXAMPLE_B,))
    for key, value in EXAMPLE_A.items():
        st.session_state.setdefault(key, value)

    with st.form('intake'):
        left, right = st.columns(2)
        with left:
            course = category('Program studi', COURSES, 'Course', allowed)
            mode = category('Jalur pendaftaran', MODES, 'Application_mode', allowed)
            order = st.selectbox('Urutan pilihan', allowed['Application_order'], key='Application_order',
                                 help='Gunakan kode urutan dari sistem pendaftaran. Hanya kode yang pernah dilatih.')
            st.caption('Jadwal siang/malam mengikuti program studi pada data historis.')
        with right:
            qualification = category('Kualifikasi sebelumnya', QUALIFICATIONS, 'Previous_qualification', allowed)
            previous = st.number_input('Nilai kualifikasi sebelumnya (0–200)', min_value=0.0, max_value=200.0,
                                       step=0.1, format='%.2f', key='Previous_qualification_grade')
            admission = st.number_input('Nilai masuk (0–200)', min_value=0.0, max_value=200.0, step=0.1,
                                        format='%.2f', key='Admission_grade')
        submitted = st.form_submit_button('Hitung skor risiko', type='primary')

    if submitted:
        row = {'Application_mode': mode, 'Course': course,
               'Daytime_evening_attendance': bundle['course_schedule'][course],
               'Previous_qualification': qualification, 'Application_order': order,
               'Previous_qualification_grade': previous, 'Admission_grade': admission}
        outside = any(not low <= row[field] <= high for field, (low, high) in bundle['grade_bounds'].items())
        st.session_state['invalid_result'] = outside
        if outside:
            st.session_state.pop('last_result', None)
        else:
            index = list(pipeline.classes_).index(bundle['positive_class'])
            score = float(pipeline.predict_proba(pd.DataFrame([row], columns=bundle['features']))[0, index])
            st.session_state['last_result'] = score

    st.subheader('Hasil skrining')
    if st.session_state.get('invalid_result'):
        bounds = ' dan '.join(f'{low:g}–{high:g}' for low, high in bundle['grade_bounds'].values())
        st.error(f'Skor tidak dihitung. Masukkan nilai kualifikasi dan nilai masuk dalam rentang data latih ({bounds}).')
    elif 'last_result' in st.session_state:
        score = st.session_state['last_result']
        priority = score >= threshold
        m1, m2 = st.columns(2)
        m1.metric('Skor dropout', id_number(score))
        m2.metric('Status peninjauan', 'Prioritas tinjau' if priority else 'Pemantauan rutin')
        if priority:
            st.warning('Tawarkan sesi awal dengan wali akademik. Tinjau konteks mahasiswa sebelum menentukan dukungan.')
        else:
            st.info('Lanjutkan pemantauan rutin. Skor rendah tidak menutup akses pendampingan.')
    else:
        st.info('Hasil muncul setelah Anda memilih “Hitung skor risiko”.')
    st.caption(f'Skor bukan probabilitas terkalibrasi. Status ditentukan pada ambang {id_number(threshold)}; '
               'perbandingan memakai angka sebelum pembulatan.')

    with st.expander('Tentang model dan batas penggunaan'):
        metrics = bundle['test_metrics']
        st.write(f"**{bundle['model_name']}** · Holdout historis: AP {id_number(metrics['AP'])}, "
                 f"precision {id_number(metrics['Precision'] * 100, 1)}%, recall {id_number(metrics['Recall'] * 100, 1)}%.")
        st.write('Model dilatih hanya pada mahasiswa berstatus Dropout dan Graduate. Mahasiswa berstatus Enrolled '
                 'dikeluarkan dari pelatihan karena status akhirnya belum diketahui, dan disiapkan sebagai data '
                 'prediksi di masa depan. Tidak ada pengujian pada kohort baru.')
        st.write('Gunakan hanya untuk menawarkan dukungan, bukan untuk menolak pendaftaran, memberikan sanksi, '
                 'atau membatasi akses layanan.')


if __name__ == '__main__':
    main()
