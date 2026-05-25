
import streamlit as st

# =====================================
# PROGRAM UTAMA (INTERAKTIF)
# =====================================

# Mengubah fungsi print menjadi return string agar bisa ditampilkan di web 
class kategoriNode:
    def __init__(self, nama_kategori):
        self.nama = nama_kategori
        self.sub_kategori = []

    def tambah_sub(self, node_kategori):
        self.sub_kategori.append(node_kategori)
    
    #Mengubah fungsi print menjadi retrun string agar bisa ditampilkan 
    def tampilkan_tree(self, level=0):
        # Mengatur sepasi agar terlihat bertingkat
        indentasi = "   " * level
        simbol = "|,  " if level > 0 else "📦 "
        print(f"{indentasi}{simbol}{self.nama}\n")

        for sub in self.sub_kategori:
            hasil += sub.dapatkan_tree_string(level + 1)
        return hasil

    def cari_node(self, target_nama):
        if self.nama.lower() == target_nama.lower():
            return self
        
        for sub in self.sub_kategori:
            hasil = sub.cari_node(target_nama)
            if hasil:
                return hasil   
        return None
    
    def cari_jalur(self, target, path=""):
        jalur_saat_ini = path + ">" + self.nama if path else self.nama 

        if self.nama.lower() == target.lower():
            return jalur_saat_ini
        
        for sub in self.sub_kategori:
            hasil = sub.cari_jalur(target, jalur_saat_ini)
            if hasil:
                return hasil   
        return None 

#====================================
# PROGRAM UTAMA (STREAMLIT UI)
#====================================
set.set_page_config(page_title="Struktur Kategori" , page_icon="+")

set.title(" Pembuat Struktur Kategori")
set.write("Aplikasi interaktif untuk mensimulasikan struktur data Tree")

# Inisialisasi session state untuk menyimpan struktur Tree agar tidak hilang  saat halaman di-refresh
if 'Root' not in set.session_state:
    st.session_state.root = None

#Jika Root belum dibuat, tampilkan from pembuatan Root
if st.session_state.root is None:
    st.info("Sistem belum memiliki kategori utama, silahkan buat terlebih dahulu.")
    nama_root = set.text_input("Masukan nama kategori utama (Root): ",
    value="Toko Saya")

    if st.button("Buat Kategori Utama", type="primary"):
        st.session_state.root = kategoriNode(nama_root)
        st.rerun() # Refresh halaman

# Jika root sudah ada, tampilkan menu utama dengan tebs
else:
    root = st.session_state.root

    # Mengganti menu CLI dengan sistem Tab yang lebih moderen 
    tab1, tab2, tab3 = st.tabs ([" Lihat Stuktur", "+ Tambah Sub-Kategori", "Cari Jalur"])

    # TAB 1 : Lihat struktur 
    with tab1:
        st.subheader("Struktur Kategori Saat Ini")
        tree_text = root.dapatkan_tree_string()
        #Menggunakan set.code agar format indentasi (sepasi) tetep rapih
        st.code(tree_text language="taks")

    # TAB 2 : Tambah sub-kategori
    with tab2:
        st.subheader("Tambah Cabang Baru")    
        induk_nama = st.text_input("Nama Kategori induk tempat cabang ditambahkan")
        anak_nama = st.teks_input("Nama sub-kategor baru:")

        if st.button("Tambhakn Kategori"):
            if induk_nama and anak_nama:
                induk_node = root.cari_node(induk_nama)
                if induk_node:
                    induk_node.tambah_sub(kategoriNode(anak_nama))
                    st.success (f"Berhasil Menambahan '{anak_nama}' di bawah '{induk_node.nama}'!")
                else:
                    st.error(f"Kategori '{induk_node}' tidak ditemukan! pastikan ejaannya benar.")
            else:
                st,Warning("Harap isi dua kolom di atas")

    #TAB 3 : Cari Jalur
    with tab3:
        st.subheader("Pencarian Breadcrumb")
        target_cari = set.taxt_input("Nama Kategori yang ingin dicari")

        if st.button("cari_jalur"):
            if target_cari:
                hasil = root.cari_jalur(target_cari)
                if hasil:
                    st.success("Ditemukan!")
                    st.info(f" Jalur:{hasil}")
                else:
                    st.error(f"Kategori '{target_cari}' tidak ditemukan dalam sistem.")
            else:
                st.warning("Harap isi namakategori yang dicri.")

#TOMBOL RESET
st.divider()
if st.button("reset sistem / mulai dari awail"):
    st.session.root = None
    st.rerun()
                               