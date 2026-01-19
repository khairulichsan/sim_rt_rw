from django.db import models
from django.contrib.auth.models import User
import datetime

# ==========================================
# 1. DATA WARGA (BERDIRI SENDIRI)
# ==========================================
class Warga(models.Model):
    # --- A. DATA KELUARGA ---
    no_kk = models.CharField(max_length=16, verbose_name="Nomor Kartu Keluarga")
    nama_kepala_keluarga = models.CharField(max_length=100, help_text="Sesuai yang tertera di KK")
    
    EKONOMI_CHOICES = [
        ('Mampu', 'Mampu'), 
        ('Menengah', 'Menengah'), 
        ('Kurang Mampu', 'Kurang Mampu')
    ]
    status_ekonomi = models.CharField(max_length=20, choices=EKONOMI_CHOICES, default='Menengah')
    
    # --- B. IDENTITAS DIRI ---
    nik = models.CharField(max_length=16, unique=True, verbose_name="NIK")
    nama_lengkap = models.CharField(max_length=100)
    tempat_lahir = models.CharField(max_length=50)
    tanggal_lahir = models.DateField()
    
    JK_CHOICES = [('L', 'Laki-laki'), ('P', 'Perempuan')]
    jenis_kelamin = models.CharField(max_length=1, choices=JK_CHOICES)
    
    # --- C. DATA AGAMA & PENDIDIKAN ---
    AGAMA_CHOICES = [
        ('Islam', 'Islam'), ('Kristen', 'Kristen'), ('Katolik', 'Katolik'), 
        ('Hindu', 'Hindu'), ('Budha', 'Budha'), ('Konghucu', 'Konghucu'), ('Lainnya', 'Lainnya')
    ]
    agama = models.CharField(max_length=20, choices=AGAMA_CHOICES)
    
    PENDIDIKAN_CHOICES = [
        ('Tidak/Belum Sekolah', 'Tidak/Belum Sekolah'),
        ('SD/Sederajat', 'SD/Sederajat'),
        ('SLTP/Sederajat', 'SLTP/Sederajat'),
        ('SLTA/Sederajat', 'SLTA/Sederajat'),
        ('D1/D2', 'D1/D2'),
        ('D3', 'D3'),
        ('S1/D4', 'S1/D4'),
        ('S2', 'S2'),
        ('S3', 'S3')
    ]
    pendidikan = models.CharField(max_length=30, choices=PENDIDIKAN_CHOICES)
    jenis_pekerjaan = models.CharField(max_length=100) 
    
    # --- D. STATUS PERKAWINAN & HUBUNGAN ---
    KAWIN_CHOICES = [
        ('Belum Kawin', 'Belum Kawin'), 
        ('Kawin', 'Kawin'), 
        ('Cerai Hidup', 'Cerai Hidup'), 
        ('Cerai Mati', 'Cerai Mati')
    ]
    status_perkawinan = models.CharField(max_length=20, choices=KAWIN_CHOICES)
    
    HUBUNGAN_CHOICES = [
        ('Kepala Keluarga', 'Kepala Keluarga'),
        ('Suami', 'Suami'),
        ('Istri', 'Istri'),
        ('Anak', 'Anak'),
        ('Menantu', 'Menantu'),
        ('Cucu', 'Cucu'),
        ('Orang Tua', 'Orang Tua'),
        ('Mertua', 'Mertua'),
        ('Famili Lain', 'Famili Lain'),
        ('Pembantu', 'Pembantu'),
        ('Lainnya', 'Lainnya')
    ]
    status_hubungan_dalam_keluarga = models.CharField(max_length=20, choices=HUBUNGAN_CHOICES)
    
    # --- E. KEWARGANEGARAAN ---
    WN_CHOICES = [('WNI', 'WNI'), ('WNA', 'WNA')]
    kewarganegaraan = models.CharField(max_length=3, choices=WN_CHOICES, default='WNI')
    no_paspor = models.CharField(max_length=30, blank=True, null=True, verbose_name="No. Paspor")
    no_kitas_kitap = models.CharField(max_length=30, blank=True, null=True, verbose_name="No. KITAS/KITAP")
    
    # --- F. NAMA ORANG TUA ---
    nama_ayah = models.CharField(max_length=100)
    nama_ibu = models.CharField(max_length=100)
    
    # Kontak & Foto
    no_hp = models.CharField(max_length=15, blank=True)
    email = models.EmailField(blank=True)
    foto_profil = models.ImageField(upload_to='warga/', blank=True, null=True)
    
    # Status Data
    is_active = models.BooleanField(default=True)

    def hitung_usia(self):
        today = datetime.date.today()
        return today.year - self.tanggal_lahir.year - ((today.month, today.day) < (self.tanggal_lahir.month, self.tanggal_lahir.day))

    def __str__(self):
        return f"{self.nama_lengkap} ({self.nik})"

# ==========================================
# 2. DATA RUMAH (ALAMAT & PENGHUNI)
# ==========================================
class DataRumah(models.Model):
    # Alamat Wilayah Administratif
    alamat_jalan = models.CharField(max_length=150, help_text="Nama Jalan / Gang")
    nomor_rumah = models.CharField(max_length=10)
    blok = models.CharField(max_length=5, blank=True)
    rt = models.CharField(max_length=5, default="01")
    rw = models.CharField(max_length=5, default="05")
    desa_kelurahan = models.CharField(max_length=50)
    kecamatan = models.CharField(max_length=50)
    kabupaten_kota = models.CharField(max_length=50)
    provinsi = models.CharField(max_length=50)
    kodepos = models.CharField(max_length=10)
    
    # Status Kepemilikan Rumah
    status_rumah = models.CharField(max_length=20, choices=[('Milik', 'Milik Sendiri'), ('Sewa', 'Sewa/Kontrak'), ('Kos', 'Indekos')])
    foto_rumah = models.ImageField(upload_to='rumah/', blank=True, null=True)

    # RELASI PENGHUNI (Satu Rumah bisa banyak Warga)
    penghuni = models.ManyToManyField(Warga, blank=True, related_name='tempat_tinggal')

    # Logika untuk menampilkan Info Rumah
    def info_penghuni(self):
        jumlah = self.penghuni.count()
        if jumlah == 0:
            return "Rumah Kosong"
        else:
            # Ambil nama kepala keluarga atau salah satu penghuni
            return f"Dihuni {jumlah} Orang"

    def __str__(self):
        status_hunian = " (KOSONG)" if self.penghuni.count() == 0 else ""
        return f"{self.alamat_jalan} No.{self.nomor_rumah} Blok {self.blok}{status_hunian}"

# ==========================================
# 3. MODEL PENDUKUNG LAINNYA
# ==========================================

class AduanWarga(models.Model):
    pelapor = models.CharField(max_length=100, help_text="Nama Pelapor") 
    judul = models.CharField(max_length=100)
    isi_aduan = models.TextField()
    kategori = models.CharField(max_length=20, choices=[('Fasilitas', 'Fasilitas Umum'), ('Keamanan', 'Keamanan'), ('Administrasi', 'Administrasi'), ('Lainnya', 'Lainnya')])
    foto_bukti = models.ImageField(upload_to='aduan/', blank=True)
    status = models.CharField(max_length=20, default='Masuk')
    tanggapan_rt = models.TextField(blank=True)
    tanggal_lapor = models.DateTimeField(auto_now_add=True)

class Berita(models.Model):
    judul = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    konten = models.TextField()
    gambar_utama = models.ImageField(upload_to='berita/')
    penulis = models.ForeignKey(User, on_delete=models.CASCADE)
    tanggal_posting = models.DateTimeField(auto_now_add=True)
    kategori = models.CharField(max_length=20, choices=[('Pengumuman', 'Pengumuman'), ('Kegiatan', 'Kegiatan'), ('Berita', 'Berita')])

class KasRT(models.Model):
    tipe = models.CharField(max_length=10, choices=[('Masuk', 'Pemasukan'), ('Keluar', 'Pengeluaran')])
    nominal = models.DecimalField(max_digits=15, decimal_places=2)
    keterangan = models.CharField(max_length=200)
    tanggal = models.DateField(default=datetime.date.today)

class LayananSurat(models.Model):
    pemohon = models.ForeignKey(Warga, on_delete=models.CASCADE) 
    jenis_surat = models.CharField(max_length=50)
    keperluan = models.TextField()
    tanggal_request = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='Pending')

class JadwalRonda(models.Model):
    tanggal = models.DateField()
    petugas = models.ManyToManyField(Warga)
    catatan_kejadian = models.TextField(blank=True)

class MutasiWarga(models.Model):
    warga = models.ForeignKey(Warga, on_delete=models.CASCADE)
    jenis_mutasi = models.CharField(max_length=20, choices=[('Masuk', 'Pindah Masuk'), ('Keluar', 'Pindah Keluar'), ('Meninggal', 'Meninggal Dunia')])
    tanggal_mutasi = models.DateField()
    keterangan = models.TextField()
    file_pendukung = models.FileField(upload_to='mutasi/', blank=True, null=True)

class Kendaraan(models.Model):
    pemilik = models.ForeignKey(Warga, on_delete=models.CASCADE)
    jenis = models.CharField(max_length=10, choices=[('Motor', 'Motor'), ('Mobil', 'Mobil')])
    merk = models.CharField(max_length=50)
    plat_nomor = models.CharField(max_length=15)
    foto_kendaraan = models.ImageField(upload_to='kendaraan/', blank=True)

class BukuTamu(models.Model):
    nama_tamu = models.CharField(max_length=100)
    mengunjungi_warga = models.ForeignKey(Warga, on_delete=models.CASCADE, related_name='tamu_mengunjungi')
    keperluan = models.TextField()
    waktu_datang = models.DateTimeField(auto_now_add=True)
    waktu_pulang = models.DateTimeField(null=True, blank=True)
    foto_ktp_tamu = models.ImageField(upload_to='tamu/', blank=True)

class ProgramBansos(models.Model):
    nama_program = models.CharField(max_length=100)
    keterangan = models.TextField()
    kuota = models.IntegerField(default=0)
    tanggal_mulai = models.DateField()
    penerima = models.ManyToManyField(Warga, blank=True, related_name='bansos_diterima')

class Agenda(models.Model):
    nama_acara = models.CharField(max_length=100)
    tanggal = models.DateTimeField()
    lokasi = models.CharField(max_length=100)
    deskripsi = models.TextField()
    foto_poster = models.ImageField(upload_to='agenda/', blank=True)

class Galeri(models.Model):
    agenda = models.ForeignKey(Agenda, on_delete=models.CASCADE, null=True, blank=True)
    judul_foto = models.CharField(max_length=100)
    file_foto = models.ImageField(upload_to='galeri/')

class TagihanIuran(models.Model):
    nama_tagihan = models.CharField(max_length=100) 
    periode = models.DateField()
    nominal_baku = models.DecimalField(max_digits=12, decimal_places=2, default=50000)
    
    def __str__(self):
        return self.nama_tagihan

class PembayaranIuran(models.Model):
    tagihan = models.ForeignKey(TagihanIuran, on_delete=models.CASCADE)
    warga = models.ForeignKey(Warga, on_delete=models.CASCADE)
    tanggal_bayar = models.DateTimeField(auto_now_add=True)
    nominal_dibayar = models.DecimalField(max_digits=12, decimal_places=2)
    bukti_transfer = models.ImageField(upload_to='bukti_bayar/', blank=True)
    status_verifikasi = models.BooleanField(default=False, help_text="Centang jika uang sudah diterima Bendahara")

    def __str__(self):
        return f"{self.warga.nama_lengkap} - {self.tagihan.nama_tagihan}"