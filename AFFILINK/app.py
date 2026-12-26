import streamlit as st
import pandas as pd
from datetime import datetime

# ============================================================
# AFFILINK - Sistem Pengelolaan dan Analisis Affiliate Marketing
# Jalankan dengan: streamlit run app.py
# ============================================================

st.set_page_config(
    page_title="AFFILINK | Affiliate Management",
    page_icon="🔗",
    layout="wide"
)

# ------------------------- TAMPILAN -------------------------
st.markdown("""
<style>
    .main {background-color: #f7f8fc;}
    .block-container {padding-top: 1.5rem; padding-bottom: 2rem;}
    [data-testid="stSidebar"] {background: #171b35;}
    /* Paksa seluruh teks sidebar menjadi putih */
[data-testid="stSidebar"] {
    color: white !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] div {
    color: white !important;
}

/* Teks di dalam kotak pilihan tetap hitam */
[data-testid="stSidebar"] div[data-baseweb="select"] span {
    color: black !important;
}
    .hero {
        background: linear-gradient(110deg, #252b59, #6654c8);
        padding: 28px; border-radius: 18px; color: white;
        margin-bottom: 18px;
    }
    .hero h1 {color: white; margin-bottom: 5px;}
    .hero p {color: #ecebff; margin-bottom: 0;}
    div[data-testid="stMetric"] {
        background: white; border: 1px solid #ececf4;
        padding: 15px; border-radius: 13px;
    }
</style>
""", unsafe_allow_html=True)

# ------------------------- DATA AWAL -------------------------
# List berisi sekumpulan data yang dapat bertambah.
# Dictionary menyimpan data dalam pasangan key-value.
# Tuple menyimpan pilihan yang relatif tetap.
JENIS_AKUN = ("Admin", "Perusahaan", "Affiliate")
STATUS_TRANSAKSI = ("Berhasil", "Batal")
KATEGORI_PRODUK = ("Kecantikan", "Fashion", "Makanan", "Elektronik", "Lainnya")

def rupiah(angka):
    """Mengubah angka menjadi format mata uang Rupiah."""
    return "Rp" + f"{angka:,.0f}".replace(",", ".")

def siapkan_data():
    """Membuat data simulasi saat aplikasi pertama kali dibuka."""
    if "data_siap" not in st.session_state:
        st.session_state.perusahaan = {
            "nama": "Glow Beauty Indonesia",
            "biaya_operasional": 100000
        }

        st.session_state.affiliate = [
            {"id": 1, "nama": "Alya", "email": "alya@email.com"},
            {"id": 2, "nama": "Bima", "email": "bima@email.com"},
            {"id": 3, "nama": "Citra", "email": "citra@email.com"}
        ]

        st.session_state.produk = [
            {
                "id": 1, "nama": "Serum Brightening",
                "kategori": "Kecantikan", "harga": 100000,
                "modal": 50000, "komisi": 10, "stok": 100,
                "merchant": "Glow Beauty Indonesia"
            },
            {
                "id": 2, "nama": "Sunscreen SPF 50",
                "kategori": "Kecantikan", "harga": 85000,
                "modal": 40000, "komisi": 12, "stok": 80,
                "merchant": "Glow Beauty Indonesia"
            },
            {
                "id": 3, "nama": "Lip Tint",
                "kategori": "Kecantikan", "harga": 60000,
                "modal": 25000, "komisi": 8, "stok": 120,
                "merchant": "Glow Beauty Indonesia"
            }
        ]

        st.session_state.kerja_sama = [
            {"id": 1, "affiliate_id": 1, "produk_id": 1, "status": "Disetujui"},
            {"id": 2, "affiliate_id": 2, "produk_id": 1, "status": "Disetujui"},
            {"id": 3, "affiliate_id": 3, "produk_id": 2, "status": "Menunggu"}
        ]

        st.session_state.transaksi = [
            {
                "id": 1, "tanggal": "2026-12-20", "affiliate_id": 1,
                "produk_id": 1, "jumlah": 6, "status": "Berhasil",
                "operasional": 60000
            },
            {
                "id": 2, "tanggal": "2026-12-21", "affiliate_id": 2,
                "produk_id": 1, "jumlah": 4, "status": "Berhasil",
                "operasional": 40000
            },
            {
                "id": 3, "tanggal": "2026-12-22", "affiliate_id": 1,
                "produk_id": 2, "jumlah": 2, "status": "Batal",
                "operasional": 0
            }
        ]
        st.session_state.data_siap = True

siapkan_data()

# ------------------------- FUNGSI PENCARIAN DATA -------------------------
def cari_produk(produk_id):
    # Contoh perulangan while untuk mencari produk berdasarkan ID.
    indeks = 0
    while indeks < len(st.session_state.produk):
        produk = st.session_state.produk[indeks]
        if produk["id"] == produk_id:
            return produk
        indeks += 1
    return None

def cari_affiliate(affiliate_id):
    for affiliate in st.session_state.affiliate:
        if affiliate["id"] == affiliate_id:
            return affiliate
    return None

def nama_produk(produk_id):
    produk = cari_produk(produk_id)
    return produk["nama"] if produk else "Produk tidak ditemukan"

def nama_affiliate(affiliate_id):
    affiliate = cari_affiliate(affiliate_id)
    return affiliate["nama"] if affiliate else "Affiliate tidak ditemukan"

def kerja_sama_disetujui(affiliate_id, produk_id):
    for kerja in st.session_state.kerja_sama:
        if (kerja["affiliate_id"] == affiliate_id
                and kerja["produk_id"] == produk_id
                and kerja["status"] == "Disetujui"):
            return True
    return False

# ------------------------- PERHITUNGAN -------------------------
def hitung_transaksi(transaksi):
    """Transaksi batal bernilai nol untuk penjualan dan komisi."""
    produk = cari_produk(transaksi["produk_id"])
    if not produk or transaksi["status"] != "Berhasil":
        return {
            "penjualan": 0, "modal": 0, "komisi": 0,
            "operasional": 0, "keuntungan": 0
        }

    penjualan = produk["harga"] * transaksi["jumlah"]
    modal = produk["modal"] * transaksi["jumlah"]
    komisi = penjualan * produk["komisi"] / 100
    operasional = transaksi["operasional"]
    keuntungan = penjualan - modal - komisi - operasional

    return {
        "penjualan": penjualan,
        "modal": modal,
        "komisi": komisi,
        "operasional": operasional,
        "keuntungan": keuntungan
    }

def ringkasan():
    """Mengambil seluruh angka dari daftar transaksi yang sama."""
    total = {
        "penjualan": 0, "modal": 0, "komisi": 0,
        "operasional": 0, "keuntungan": 0,
        "berhasil": 0, "batal": 0
    }
    for transaksi in st.session_state.transaksi:
        hasil = hitung_transaksi(transaksi)
        for kunci in ("penjualan", "modal", "komisi", "operasional", "keuntungan"):
            total[kunci] += hasil[kunci]
        if transaksi["status"] == "Berhasil":
            total["berhasil"] += 1
        else:
            total["batal"] += 1
    return total

def data_transaksi_tabel():
    baris = []
    for transaksi in st.session_state.transaksi:
        hasil = hitung_transaksi(transaksi)
        baris.append({
            "ID": transaksi["id"],
            "Tanggal": transaksi["tanggal"],
            "Affiliate": nama_affiliate(transaksi["affiliate_id"]),
            "Produk": nama_produk(transaksi["produk_id"]),
            "Jumlah": transaksi["jumlah"],
            "Status": transaksi["status"],
            "Penjualan": hasil["penjualan"],
            "Komisi": hasil["komisi"],
            "Keuntungan": hasil["keuntungan"]
        })
    return pd.DataFrame(baris)

def data_kerja_sama_tabel():
    baris = []
    for kerja in st.session_state.kerja_sama:
        baris.append({
            "ID": kerja["id"],
            "Affiliate": nama_affiliate(kerja["affiliate_id"]),
            "Produk": nama_produk(kerja["produk_id"]),
            "Status": kerja["status"]
        })
    return pd.DataFrame(baris)

def produk_tabel():
    return pd.DataFrame(st.session_state.produk)

def analisis_performa():
    hasil_affiliate = {}
    hasil_produk = {}
    for transaksi in st.session_state.transaksi:
        if transaksi["status"] == "Berhasil":
            nilai = hitung_transaksi(transaksi)["penjualan"]
            nama_a = nama_affiliate(transaksi["affiliate_id"])
            nama_p = nama_produk(transaksi["produk_id"])
            hasil_affiliate[nama_a] = hasil_affiliate.get(nama_a, 0) + nilai
            hasil_produk[nama_p] = hasil_produk.get(nama_p, 0) + nilai
    return hasil_affiliate, hasil_produk

# ------------------------- HEADER & PILIHAN AKUN -------------------------
st.sidebar.markdown("# 🔗 AFFILINK")
st.sidebar.caption("Affiliate Management System")
st.sidebar.divider()

jenis_akun = st.sidebar.selectbox("Masuk sebagai", JENIS_AKUN)
daftar_nama = {
    "Admin": ["Administrator"],
    "Perusahaan": [st.session_state.perusahaan["nama"]],
    "Affiliate": [a["nama"] for a in st.session_state.affiliate]
}
nama_login = st.sidebar.selectbox("Pilih pengguna", daftar_nama[jenis_akun])

st.sidebar.divider()
st.sidebar.caption("Simulasi aplikasi pembelajaran Python")
st.sidebar.caption("Data tersimpan selama sesi aplikasi aktif.")

st.markdown("""
<div class="hero">
    <h1>🔗 AFFILINK</h1>
    <p>Connecting • Managing • Analyzing</p>
    <p>Platform simulasi pengelolaan affiliate marketing.</p>
</div>
""", unsafe_allow_html=True)

st.write(f"Selamat datang, **{nama_login}**! Anda masuk sebagai **{jenis_akun}**.")

# ------------------------- MENU SESUAI PERAN -------------------------
if jenis_akun == "Admin":
    menu = st.sidebar.radio("Menu Utama", [
        "Dashboard", "Data Affiliate", "Data Produk",
        "Kerja Sama", "Transaksi", "Laporan & Analisis"
    ])
elif jenis_akun == "Perusahaan":
    menu = st.sidebar.radio("Menu Perusahaan", [
        "Dashboard", "Data Produk", "Kerja Sama",
        "Transaksi", "Laporan & Analisis"
    ])
else:
    menu = st.sidebar.radio("Menu Affiliate", [
        "Dashboard", "Cari Produk", "Kerja Sama Saya",
        "Input Transaksi", "Komisi Saya"
    ])

# ------------------------- DASHBOARD -------------------------
if menu == "Dashboard":
    st.subheader("📊 Dashboard")
    total = ringkasan()
    kolom = st.columns(4)
    kolom[0].metric("Total Penjualan", rupiah(total["penjualan"]))
    kolom[1].metric("Transaksi Berhasil", total["berhasil"])
    kolom[2].metric("Total Komisi", rupiah(total["komisi"]))
    kolom[3].metric("Keuntungan", rupiah(total["keuntungan"]))

    st.markdown("#### Aktivitas Transaksi Terbaru")
    df = data_transaksi_tabel()
    if not df.empty:
        st.dataframe(df.tail(5), use_container_width=True, hide_index=True)
    else:
        st.info("Belum ada transaksi.")

    if jenis_akun == "Affiliate":
        affiliate_id = next(a["id"] for a in st.session_state.affiliate if a["nama"] == nama_login)
        komisi_pribadi = sum(
            hitung_transaksi(t)["komisi"]
            for t in st.session_state.transaksi
            if t["affiliate_id"] == affiliate_id
        )
        st.info(f"Total komisi Anda saat ini: **{rupiah(komisi_pribadi)}**")

# ------------------------- DATA AFFILIATE -------------------------
elif menu == "Data Affiliate":
    st.subheader("👥 Data Affiliate")
    st.dataframe(pd.DataFrame(st.session_state.affiliate), use_container_width=True, hide_index=True)
    with st.expander("Tambah affiliate baru"):
        with st.form("form_affiliate"):
            nama = st.text_input("Nama affiliate")
            email = st.text_input("Email")
            simpan = st.form_submit_button("Tambah Affiliate")
        if simpan:
            if nama.strip() and email.strip():
                id_baru = max([a["id"] for a in st.session_state.affiliate], default=0) + 1
                st.session_state.affiliate.append({"id": id_baru, "nama": nama, "email": email})
                st.success("Affiliate berhasil ditambahkan.")
                st.rerun()
            else:
                st.error("Nama dan email wajib diisi.")

# ------------------------- DATA PRODUK -------------------------
elif menu in ("Data Produk", "Cari Produk"):
    st.subheader("🛍️ " + ("Daftar Produk" if menu == "Data Produk" else "Cari Produk untuk Dipromosikan"))
    for produk in st.session_state.produk:
        with st.container(border=True):
            c1, c2, c3 = st.columns([3, 2, 2])
            c1.markdown(f"**{produk['nama']}**")
            c1.caption(f"{produk['kategori']} • Stok {produk['stok']}")
            c2.write(f"Harga: **{rupiah(produk['harga'])}**")
            c2.write(f"Modal: {rupiah(produk['modal'])}")
            c3.write(f"Komisi: **{produk['komisi']}%**")
            c3.write(f"Merchant: {produk['merchant']}")

    if jenis_akun in ("Admin", "Perusahaan"):
        with st.expander("➕ Tambahkan produk baru"):
            with st.form("form_produk"):
                nama = st.text_input("Nama produk")
                kategori = st.selectbox("Kategori", KATEGORI_PRODUK)
                harga = st.number_input("Harga jual (Rp)", min_value=1, value=100000, step=5000)
                modal = st.number_input("Modal produk (Rp)", min_value=0, value=50000, step=5000)
                komisi = st.number_input("Komisi affiliate (%)", min_value=0.0, max_value=100.0, value=10.0)
                stok = st.number_input("Stok", min_value=0, value=50, step=1)
                simpan = st.form_submit_button("Simpan Produk")
            if simpan:
                if nama.strip() and modal <= harga:
                    id_baru = max([p["id"] for p in st.session_state.produk], default=0) + 1
                    st.session_state.produk.append({
                        "id": id_baru, "nama": nama, "kategori": kategori,
                        "harga": int(harga), "modal": int(modal),
                        "komisi": float(komisi), "stok": int(stok),
                        "merchant": st.session_state.perusahaan["nama"]
                    })
                    st.success("Produk berhasil ditambahkan.")
                    st.rerun()
                else:
                    st.error("Nama produk wajib diisi dan modal tidak boleh melebihi harga jual.")

# ------------------------- KERJA SAMA -------------------------
elif menu in ("Kerja Sama", "Kerja Sama Saya"):
    st.subheader("🤝 Pengelolaan Kerja Sama Affiliate")
    if not st.session_state.kerja_sama:
        st.info("Belum ada pengajuan kerja sama.")
    else:
        st.dataframe(data_kerja_sama_tabel(), use_container_width=True, hide_index=True)

    if jenis_akun == "Affiliate":
        affiliate_id = next(a["id"] for a in st.session_state.affiliate if a["nama"] == nama_login)
        st.markdown("#### Ajukan kerja sama")
        with st.form("form_kerja_sama"):
            produk_pilihan = st.selectbox(
                "Pilih produk",
                st.session_state.produk,
                format_func=lambda p: f"{p['nama']} - Komisi {p['komisi']}%"
            )
            ajukan = st.form_submit_button("Kirim Pengajuan")
        if ajukan:
            sudah_ada = any(
                k["affiliate_id"] == affiliate_id and k["produk_id"] == produk_pilihan["id"]
                for k in st.session_state.kerja_sama
            )
            if sudah_ada:
                st.warning("Anda sudah pernah mengajukan kerja sama untuk produk ini.")
            else:
                id_baru = max([k["id"] for k in st.session_state.kerja_sama], default=0) + 1
                st.session_state.kerja_sama.append({
                    "id": id_baru, "affiliate_id": affiliate_id,
                    "produk_id": produk_pilihan["id"], "status": "Menunggu"
                })
                st.success("Pengajuan berhasil dikirim ke perusahaan.")
                st.rerun()

    if jenis_akun in ("Admin", "Perusahaan"):
        st.markdown("#### Tinjau pengajuan")
        pengajuan = [k for k in st.session_state.kerja_sama if k["status"] == "Menunggu"]
        if pengajuan:
            pilihan = st.selectbox(
                "Pilih pengajuan",
                pengajuan,
                format_func=lambda k: f"{nama_affiliate(k['affiliate_id'])} - {nama_produk(k['produk_id'])}"
            )
            c1, c2 = st.columns(2)
            if c1.button("✅ Setujui", use_container_width=True):
                pilihan["status"] = "Disetujui"
                st.success("Kerja sama disetujui.")
                st.rerun()
            if c2.button("❌ Tolak", use_container_width=True):
                pilihan["status"] = "Ditolak"
                st.warning("Pengajuan ditolak.")
                st.rerun()
        else:
            st.info("Tidak ada pengajuan yang menunggu persetujuan.")

# ------------------------- INPUT TRANSAKSI -------------------------
elif menu in ("Transaksi", "Input Transaksi"):
    st.subheader("🧾 Input Transaksi Penjualan")
    if jenis_akun == "Affiliate":
        affiliate_id = next(a["id"] for a in st.session_state.affiliate if a["nama"] == nama_login)
        affiliate_tersedia = [a for a in st.session_state.affiliate if a["id"] == affiliate_id]
    else:
        affiliate_tersedia = st.session_state.affiliate

    produk_tersedia = [
        p for p in st.session_state.produk
        if any(
            k["produk_id"] == p["id"] and k["status"] == "Disetujui"
            and (jenis_akun != "Affiliate" or k["affiliate_id"] == affiliate_id)
            for k in st.session_state.kerja_sama
        )
    ]

    if not produk_tersedia:
        st.warning("Belum ada produk dengan kerja sama yang disetujui. Ajukan atau setujui kerja sama terlebih dahulu.")
    else:
        with st.form("form_transaksi"):
            if jenis_akun == "Affiliate":
                affiliate_pilihan = affiliate_tersedia[0]
                st.text_input("Affiliate", value=affiliate_pilihan["nama"], disabled=True)
            else:
                affiliate_pilihan = st.selectbox(
                    "Affiliate", affiliate_tersedia,
                    format_func=lambda a: a["nama"]
                )
            produk_pilihan = st.selectbox(
                "Produk", produk_tersedia,
                format_func=lambda p: f"{p['nama']} ({rupiah(p['harga'])})"
            )
            jumlah = st.number_input("Jumlah produk", min_value=1, value=1, step=1)
            status = st.selectbox("Status transaksi", STATUS_TRANSAKSI)
            operasional = st.number_input(
                "Biaya operasional promosi (Rp)",
                min_value=0, value=0, step=5000
            )
            simpan = st.form_submit_button("Simpan Transaksi")
        if simpan:
            if jumlah > produk_pilihan["stok"] and status == "Berhasil":
                st.error("Jumlah transaksi melebihi stok produk.")
            else:
                id_baru = max([t["id"] for t in st.session_state.transaksi], default=0) + 1
                st.session_state.transaksi.append({
                    "id": id_baru,
                    "tanggal": datetime.now().strftime("%Y-%m-%d"),
                    "affiliate_id": affiliate_pilihan["id"],
                    "produk_id": produk_pilihan["id"],
                    "jumlah": int(jumlah),
                    "status": status,
                    "operasional": int(operasional) if status == "Berhasil" else 0
                })
                if status == "Berhasil":
                    produk_pilihan["stok"] -= int(jumlah)
                st.success("Transaksi berhasil disimpan.")
                st.rerun()

    st.markdown("#### Riwayat Transaksi")
    df = data_transaksi_tabel()
    if jenis_akun == "Affiliate":
        df = df[df["Affiliate"] == nama_login]
    st.dataframe(df, use_container_width=True, hide_index=True)

# ------------------------- KOMISI AFFILIATE -------------------------
elif menu == "Komisi Saya":
    st.subheader("💰 Komisi Saya")
    affiliate_id = next(a["id"] for a in st.session_state.affiliate if a["nama"] == nama_login)
    baris = []
    total_komisi = 0
    for transaksi in st.session_state.transaksi:
        if transaksi["affiliate_id"] == affiliate_id:
            hasil = hitung_transaksi(transaksi)
            total_komisi += hasil["komisi"]
            baris.append({
                "Tanggal": transaksi["tanggal"],
                "Produk": nama_produk(transaksi["produk_id"]),
                "Jumlah": transaksi["jumlah"],
                "Status": transaksi["status"],
                "Komisi": hasil["komisi"]
            })
    st.metric("Total Komisi", rupiah(total_komisi))
    if baris:
        st.dataframe(pd.DataFrame(baris), use_container_width=True, hide_index=True)
    else:
        st.info("Belum ada transaksi untuk akun ini.")

# ------------------------- LAPORAN & ANALISIS -------------------------
elif menu == "Laporan & Analisis":
    st.subheader("📈 Laporan Penjualan dan Analisis")
    total = ringkasan()
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Penjualan", rupiah(total["penjualan"]))
    c2.metric("Total Modal", rupiah(total["modal"]))
    c3.metric("Total Komisi", rupiah(total["komisi"]))
    c4, c5, c6 = st.columns(3)
    c4.metric("Biaya Operasional", rupiah(total["operasional"]))
    c5.metric("Keuntungan Bersih", rupiah(total["keuntungan"]))
    c6.metric("Transaksi Berhasil", total["berhasil"])

    st.markdown("#### Rincian Perhitungan")
    rincian = pd.DataFrame([
        {"Komponen": "Total Penjualan", "Nilai": total["penjualan"]},
        {"Komponen": "Total Modal", "Nilai": total["modal"]},
        {"Komponen": "Total Komisi", "Nilai": total["komisi"]},
        {"Komponen": "Biaya Operasional", "Nilai": total["operasional"]},
        {"Komponen": "Keuntungan Perusahaan", "Nilai": total["keuntungan"]}
    ])
    st.dataframe(rincian, use_container_width=True, hide_index=True)

    st.markdown("#### Performa Affiliate dan Produk")
    performa_affiliate, performa_produk = analisis_performa()
    kiri, kanan = st.columns(2)
    with kiri:
        st.write("**Penjualan per Affiliate**")
        if performa_affiliate:
            df_a = pd.DataFrame(
                [{"Affiliate": k, "Penjualan": v} for k, v in performa_affiliate.items()]
            ).sort_values("Penjualan", ascending=False)
            st.bar_chart(df_a.set_index("Affiliate"))
            st.dataframe(df_a, use_container_width=True, hide_index=True)
        else:
            st.info("Belum ada penjualan berhasil.")
    with kanan:
        st.write("**Penjualan per Produk**")
        if performa_produk:
            df_p = pd.DataFrame(
                [{"Produk": k, "Penjualan": v} for k, v in performa_produk.items()]
            ).sort_values("Penjualan", ascending=False)
            st.bar_chart(df_p.set_index("Produk"))
            st.dataframe(df_p, use_container_width=True, hide_index=True)
        else:
            st.info("Belum ada penjualan berhasil.")

    st.markdown("#### Rekomendasi Sistem")
    if performa_affiliate:
        terbaik = max(performa_affiliate, key=performa_affiliate.get)
        st.success(
            f"Affiliate **{terbaik}** memiliki nilai penjualan tertinggi "
            f"sebesar **{rupiah(performa_affiliate[terbaik])}**. "
            "Perusahaan dapat mempertimbangkan untuk melanjutkan atau meningkatkan kerja sama."
        )
    else:
        st.info("Rekomendasi akan muncul setelah terdapat transaksi berhasil.")

    if performa_produk:
        produk_terbaik = max(performa_produk, key=performa_produk.get)
        st.info(
            f"Produk dengan penjualan tertinggi adalah **{produk_terbaik}** "
            f"dengan nilai penjualan **{rupiah(performa_produk[produk_terbaik])}**."
        )

    st.markdown("#### Seluruh Riwayat Transaksi")
    st.dataframe(data_transaksi_tabel(), use_container_width=True, hide_index=True)

# ------------------------- CATATAN SISTEM -------------------------
st.sidebar.divider()
st.sidebar.caption("AFFILINK v1.0 • Project Python")
st.caption(
    "Catatan: Ini adalah aplikasi simulasi. Data tersimpan di session aplikasi "
    "dan dapat kembali ke data awal saat sesi/server dimulai ulang. "
    "Untuk penggunaan nyata, diperlukan database dan autentikasi pengguna."
)
