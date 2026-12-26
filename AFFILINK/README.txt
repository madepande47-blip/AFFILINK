AFFILINK - Sistem Pengelolaan dan Analisis Affiliate Marketing

CARA MENJALANKAN DI VS CODE
1. Install Python dan Visual Studio Code.
2. Buka folder AFFILINK di VS Code.
3. Buka terminal pada VS Code.
4. Buat virtual environment:
   python -m venv venv
5. Aktifkan:
   Windows: venv\\Scripts\\activate
   Mac/Linux: source venv/bin/activate
6. Install library:
   pip install -r requirements.txt
7. Jalankan:
   streamlit run app.py
8. Browser akan terbuka. Jika tidak, buka alamat lokal yang ditampilkan terminal,
   biasanya http://localhost:8501.

CATATAN
- Pilih jenis akun pada sidebar: Admin, Perusahaan, atau Affiliate.
- Data awal merupakan data fiktif untuk demonstrasi.
- Data disimpan selama sesi aplikasi aktif, belum menggunakan database permanen.
- Untuk pemakaian nyata, tambahkan database, autentikasi, dan pengamanan akses.
