import streamlit as st

st.set_page_config(page_title="Kasir Minimarket", page_icon="🛒", layout="centered")

# Custom CSS Dark Neon Glassmorphism
st.markdown(
    """
    <style>
    /* Latar Belakang Utama Dark Neon */
    .stApp {
        background: radial-gradient(circle at 10% 20%, rgb(18, 18, 38) 0%, rgb(30, 24, 54) 90.1%);
        background-attachment: fixed;
        color: #ffffff;
    }

    /* Efek Kaca Transparan (Glassmorphism) */
    div[data-testid="stVerticalBlock"] > div {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 15px;
    }

    /* Penyesuaian Tombol agar Lebih Menyala */
    div.stButton > button {
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.2);
        transition: all 0.3s ease;
    }

    div.stButton > button:hover {
        border-color: #a1c4fd;
        box-shadow: 0 0 10px rgba(161, 196, 253, 0.5);
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Daftar barang
BARANG = {
    "1": ("Mie Instan", 3500, "Makanan"),
    "2": ("Roti Tawar", 15000, "Makanan"),
    "3": ("Minyak Goreng 1L", 18000, "Makanan"),
    "4": ("Air Mineral 600ml", 3000, "Minuman"),
    "5": ("Susu UHT 250ml", 7000, "Minuman"),
    "6": ("Teh Botol 450ml", 4000, "Minuman"),
    "7": ("Keripik Kentang", 10000, "Snack"),
    "8": ("Cokelat Batangan", 12500, "Snack"),
    "9": ("Sabun Mandi", 4500, "Perawatan"),
    "10": ("Sampo Botol", 18500, "Perawatan")
}

if "keranjang" not in st.session_state:
    st.session_state.keranjang = []

st.title("🛒 Kasir Minimarket")

# Section 1: Pilih Barang
st.header("1. Pilih Barang")
kategori_list = ["Semua Kategori"] + sorted(list(set(v[2] for v in BARANG.values())))
kategori_terpilih = st.selectbox("Filter Kategori:", kategori_list)

opsi_barang = {}
for k, v in BARANG.items():
    nama, harga, kat = v
    if kategori_terpilih == "Semua Kategori" or kat == kategori_terpilih:
        opsi_barang[f"[{kat}] {nama} - Rp{harga:,}"] = k

pilihan = st.selectbox("Pilih Produk:", list(opsi_barang.keys()))
jumlah = st.number_input("Jumlah Beli:", min_value=1, value=1, step=1)

if st.button("➕ Tambah ke Keranjang", use_container_width=True):
    kode = opsi_barang[pilihan]
    nama, harga, _ = BARANG[kode]
    subtotal = harga * jumlah
    
    st.session_state.keranjang.append({
        "Nama": nama,
        "Harga (Rp)": harga,
        "Jumlah": jumlah,
        "Subtotal (Rp)": subtotal
    })
    st.toast(f"Ditambahkan: {jumlah}x {nama}", icon="✅")

# Section 2: Struk Belanja
if st.session_state.keranjang:
    st.divider()
    st.header("2. 🧾 Struk Belanja")
    
    st.dataframe(st.session_state.keranjang, use_container_width=True)
    
    total = sum(item["Subtotal (Rp)"] for item in st.session_state.keranjang)
    st.subheader(f"Total Belanja: Rp{total:,}")
    
    bayar = st.number_input("Jumlah Uang Bayar (Rp):", min_value=0, step=1000)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("💳 Proses Pembayaran", type="primary", use_container_width=True):
            if bayar >= total:
                kembalian = bayar - total
                st.balloons()
                st.success(f"**Pembayaran Berhasil!**\n\nKembalian: **Rp{kembalian:,}**")
            else:
                st.error(f"Uang kurang **Rp{total - bayar:,}**!")

    with col2:
        if st.button("🗑️ Transaksi Baru", use_container_width=True):
            st.session_state.keranjang = []
            st.rerun()

# Section Footer: Pesan Terima Kasih
st.divider()
st.markdown(
    """
    <div style="text-align: center; color: #a1c4fd; padding: 15px;">
        <h3>✨ Terima Kasih Telah Berbelanja! ✨</h3>
        <p>Semoga hari Anda menyenangkan. Sampai jumpa kembali di toko kami!</p>
    </div>
    """,
    unsafe_allow_html=True
)