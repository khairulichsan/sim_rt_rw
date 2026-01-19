from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum
from django.core.paginator import Paginator
from django.contrib import messages as send_messages 
from .models import *
from .forms import * 
import datetime
from django.contrib.auth.decorators import login_required
from django.utils.text import slugify

# --- DASHBOARD ADMIN ---
@login_required(login_url='login')
def dashboard_admin(request):
    # 1. LOGIKA KEPENDUDUKAN
    total_warga = Warga.objects.count()
    
    # PERBAIKAN DI SINI: Gunakan nama field baru 'status_hubungan_dalam_keluarga'
    total_kk = Warga.objects.filter(status_hubungan_dalam_keluarga='Kepala Keluarga').count()
    
    total_laki = Warga.objects.filter(jenis_kelamin='L').count()
    total_perempuan = Warga.objects.filter(jenis_kelamin='P').count()
    
    tahun_batas_lansia = datetime.date.today().year - 60
    total_lansia = Warga.objects.filter(tanggal_lahir__year__lte=tahun_batas_lansia).count()

    # Perbaikan: status_ekonomi sekarang field pilihan, bukan text bebas
    warga_kurang_mampu = Warga.objects.filter(status_ekonomi='Kurang Mampu').count()

    # 2. LOGIKA KEUANGAN
    total_masuk = KasRT.objects.filter(tipe='Masuk').aggregate(Sum('nominal'))['nominal__sum'] or 0
    total_keluar = KasRT.objects.filter(tipe='Keluar').aggregate(Sum('nominal'))['nominal__sum'] or 0
    saldo_kas = total_masuk - total_keluar
    transaksi_terbaru = KasRT.objects.all().order_by('-tanggal', '-id')[:5]

    # 3. DATA UNTUK TABEL & LIST
    daftar_warga = Warga.objects.all().order_by('-id')[:10] # Ambil 10 terbaru
    data_rumah = DataRumah.objects.all() # Untuk dropdown di modal
    
    # Ambil Total Aduan untuk Badge
    total_aduan = AduanWarga.objects.exclude(status='Selesai').count()
    aduan_aktif = AduanWarga.objects.exclude(status='Selesai').order_by('-id')[:5]
    
    surat_pending = LayananSurat.objects.filter(status='Pending').order_by('-tanggal_request')
    surat_masuk = LayananSurat.objects.filter(status='Pending').order_by('-tanggal_request') # Tambahan untuk tab surat
    
    hari_ini = datetime.date.today()
    jadwal_ronda = JadwalRonda.objects.filter(tanggal=hari_ini).first()

    # Form Kosong untuk Modal Tambah
    form_tambah = WargaForm()

    # 1. Hitung Anak-anak (< 17 Tahun)
    batas_tgl_anak = datetime.date.today() - datetime.timedelta(days=17*365)
    total_anak = Warga.objects.filter(tanggal_lahir__gt=batas_tgl_anak).count()

    # 2. Hitung Lansia (> 60 Tahun)
    batas_tgl_lansia = datetime.date.today() - datetime.timedelta(days=60*365)
    total_lansia = Warga.objects.filter(tanggal_lahir__lte=batas_tgl_lansia).count()

    # 3. Aduan Aktif (Belum Selesai)
    total_aduan_aktif = AduanWarga.objects.exclude(status='Selesai').count()

    # 4. Agenda Terdekat (1 Agenda ke depan)
    agenda_terdekat = Agenda.objects.filter(tanggal__gte=datetime.datetime.now()).order_by('tanggal').first()

    # 5. Berita Terbaru (3 Berita)
    berita_terbaru = Berita.objects.all().order_by('-tanggal_posting')[:3]
    list_tamu = BukuTamu.objects.all().order_by('-waktu_datang')

    context = {
        'total_warga': total_warga,
        'total_kk': total_kk,
        'total_laki': total_laki,
        'total_perempuan': total_perempuan,
        'warga_kurang_mampu': warga_kurang_mampu,
        'saldo_kas': saldo_kas,
        'daftar_warga': daftar_warga,
        'data_rumah': data_rumah,
        'aduan_aktif': aduan_aktif,
        'total_aduan': total_aduan,
        'surat_pending': surat_pending,
        'surat_masuk': surat_masuk,
        'jadwal_ronda': jadwal_ronda,
        'form_tambah': form_tambah,
        'transaksi_terbaru': transaksi_terbaru,
        'total_anak': total_anak,
        'total_lansia': total_lansia,
        'total_aduan_aktif': total_aduan_aktif,
        'agenda_terdekat': agenda_terdekat,
        'berita_terbaru': berita_terbaru,

        # Data List
        'list_rumah': DataRumah.objects.all(),
        'list_berita': Berita.objects.all().order_by('-tanggal_posting'),
        'list_agenda': Agenda.objects.all().order_by('tanggal'),
        'list_bansos': ProgramBansos.objects.all(),
        'list_kendaraan': Kendaraan.objects.all(),
        'list_mutasi': MutasiWarga.objects.all().order_by('-tanggal_mutasi'),
        'list_tamu': list_tamu,

        # Form Kosong untuk Modal Tambah
        'form_tambah_warga': WargaForm(), # Ganti nama biar spesifik
        'form_rumah': RumahForm(),
        'form_berita': BeritaForm(),
        'form_agenda': AgendaForm(),
        'form_bansos': BansosForm(),
        'form_kendaraan': KendaraanForm(),
        'form_mutasi': MutasiForm(),
    }
    
    return render(request, 'core/dashboard.html', context)

# --- PORTAL WARGA (HALAMAN DEPAN) ---
def portal_warga(request):
    if request.method == 'POST':
        form_aduan = AduanPublicForm(request.POST, request.FILES)
        if form_aduan.is_valid():
            form_aduan.save()
            send_messages.success(request, 'Laporan berhasil dikirim! Terima kasih.')
            return redirect('home')
        else:
            send_messages.error(request, 'Gagal mengirim laporan. Periksa inputan Anda.')
    else:
        form_aduan = AduanPublicForm()

    list_berita = Berita.objects.all().order_by('-tanggal_posting')
    paginator = Paginator(list_berita, 5) 
    page_number = request.GET.get('page')
    berita_page = paginator.get_page(page_number)

    # Statistik Publik
    total_warga = Warga.objects.count()
    total_laki = Warga.objects.filter(jenis_kelamin='L').count()
    total_perempuan = Warga.objects.filter(jenis_kelamin='P').count()
    warga_miskin = Warga.objects.filter(status_ekonomi='Kurang Mampu').count()
    
    batas_tgl_anak = datetime.date.today() - datetime.timedelta(days=17*365)
    total_anak = Warga.objects.filter(tanggal_lahir__gt=batas_tgl_anak).count()

    total_masuk = KasRT.objects.filter(tipe='Masuk').aggregate(Sum('nominal'))['nominal__sum'] or 0
    total_keluar = KasRT.objects.filter(tipe='Keluar').aggregate(Sum('nominal'))['nominal__sum'] or 0
    saldo_kas = total_masuk - total_keluar
    list_aduan_public = AduanWarga.objects.all().order_by('-tanggal_lapor')[:3]
    agenda_terdekat = Agenda.objects.filter(tanggal__gte=datetime.datetime.now()).order_by('tanggal').first()
    hari_ini = datetime.date.today()
    jadwal_ronda = JadwalRonda.objects.filter(tanggal=hari_ini).first()

    context = {
        'berita_page': berita_page,
        'form_aduan': form_aduan,
        'total_warga': total_warga,
        'total_laki': total_laki,
        'total_perempuan': total_perempuan,
        'total_anak': total_anak,
        'warga_miskin': warga_miskin,
        'saldo_kas': saldo_kas,
        'list_aduan_public': list_aduan_public,
        'agenda_terdekat': agenda_terdekat,
        'jadwal_ronda': jadwal_ronda,
    }
    return render(request, 'core/warga.html', context)

def detail_berita(request, slug_berita):
    berita = get_object_or_404(Berita, slug=slug_berita)
    berita_lain = Berita.objects.exclude(slug=slug_berita).order_by('-tanggal_posting')[:3]
    context = {'berita': berita, 'berita_lain': berita_lain}
    return render(request, 'core/detail_berita.html', context)

# --- CRUD WARGA (LOGIKA BARU) ---

def tambah_warga(request):
    if request.method == 'POST':
        form = WargaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save() # Langsung simpan, alamat sudah ada di dalam form
            send_messages.success(request, "Data warga berhasil ditambahkan.")
        else:
            send_messages.error(request, f"Gagal: {form.errors.as_text()}")
            
    return redirect('dashboard')

def edit_warga(request, id_warga):
    # 1. Cari data warga, kalau tidak ada tampilkan 404
    warga = get_object_or_404(Warga, id=id_warga)

    if request.method == 'POST':
        # 2. Masukkan data inputan ke Form, dan kaitkan dengan data warga lama (instance)
        form = WargaForm(request.POST, request.FILES, instance=warga)
        
        if form.is_valid():
            # 3. Jika data benar, Simpan
            form.save()
            send_messages.success(request, f"Data {warga.nama_lengkap} berhasil diperbarui.")
        else:
            # 4. [PENTING] Jika data salah (misal NIK kembar), kirim pesan Error
            # Ubah list error jadi teks biar bisa dibaca di notifikasi
            pesan_error = form.errors.as_text().replace('*', '') 
            send_messages.error(request, f"Gagal update: {pesan_error}")
            
    return redirect('dashboard')

def hapus_warga(request, id_warga):
    warga = get_object_or_404(Warga, id=id_warga)
    warga.delete()
    return redirect('dashboard')

def tambah_transaksi(request):
    if request.method == 'POST':
        tipe = request.POST.get('tipe')
        nominal = request.POST.get('nominal')
        keterangan = request.POST.get('keterangan')
        tanggal = request.POST.get('tanggal')
        
        KasRT.objects.create(
            tipe=tipe,
            nominal=nominal,
            keterangan=keterangan,
            tanggal=tanggal
        )
        send_messages.success(request, "Transaksi berhasil dicatat.")
    return redirect('dashboard')

# --- FUNGSI BARU: UPDATE STATUS SURAT ---
def update_status_surat(request, id_surat, status_baru):
    surat = get_object_or_404(LayananSurat, id=id_surat)
    surat.status = status_baru
    surat.save()
    
    # LOGIKA BARU: Jika disetujui, buat notifikasi di Berita
    if status_baru == 'Disetujui':
        judul_info = f"Info Surat: {surat.pemohon.nama_lengkap}"
        isi_pesan = f"Permohonan {surat.jenis_surat} anda telah DISETUJUI dan dicetak. Silakan ambil di rumah Pak RT."
        
        # Buat Berita Otomatis
        Berita.objects.create(
            judul=judul_info,
            slug=slugify(judul_info + str(surat.id)), # Slug unik
            konten=isi_pesan,
            kategori='Pengumuman',
            penulis=request.user, # Admin yang sedang login
            # Gambar bisa dikosongkan jika model allow null, atau pasang default
        )
        
        send_messages.success(request, f"Surat disetujui & Notifikasi berita diterbitkan.")
    else:
        send_messages.warning(request, f"Surat ditolak.")
        
    return redirect('dashboard')

def tambah_rumah(request):
    if request.method == 'POST':
        form = RumahForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            send_messages.success(request, "Data Rumah berhasil ditambahkan.")
    return redirect('dashboard')
def edit_rumah(request, id_rumah):
    # 1. Ambil data rumah yang mau diedit
    rumah = get_object_or_404(DataRumah, id=id_rumah)

    if request.method == 'POST':
        # 2. Masukkan data baru ke form (instance=rumah artinya mode edit)
        form = RumahForm(request.POST, request.FILES, instance=rumah)
        if form.is_valid():
            form.save()
            send_messages.success(request, f"Data rumah Blok {rumah.blok} No {rumah.nomor_rumah} berhasil diperbarui.")
        else:
            send_messages.error(request, "Gagal update rumah. Periksa inputan.")
            
    return redirect('dashboard')

def tambah_berita(request):
    if request.method == 'POST':
        form = BeritaForm(request.POST, request.FILES)
        if form.is_valid():
            berita = form.save(commit=False)
            berita.penulis = request.user # Otomatis set user login
            berita.slug = slugify(berita.judul) # Buat slug otomatis
            berita.save()
            send_messages.success(request, "Berita berhasil diterbitkan.")
    return redirect('dashboard')

def tambah_agenda(request):
    if request.method == 'POST':
        form = AgendaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            send_messages.success(request, "Agenda baru tersimpan.")
    return redirect('dashboard')

def tambah_bansos(request):
    if request.method == 'POST':
        form = BansosForm(request.POST) # Bansos biasanya tidak ada upload file
        if form.is_valid():
            form.save()
            send_messages.success(request, "Program Bansos berhasil dibuat.")
    return redirect('dashboard')

def tambah_kendaraan(request):
    if request.method == 'POST':
        form = KendaraanForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            send_messages.success(request, "Data Kendaraan tersimpan.")
    return redirect('dashboard')

def tambah_mutasi(request):
    if request.method == 'POST':
        form = MutasiForm(request.POST, request.FILES)
        if form.is_valid():
            mutasi = form.save()
            # Opsional: Nonaktifkan warga jika meninggal/pindah
            if mutasi.jenis_mutasi in ['Keluar', 'Meninggal']:
                warga = mutasi.warga
                warga.is_active = False
                warga.save()
            send_messages.success(request, "Mutasi warga tercatat.")
    return redirect('dashboard')

def tambah_surat_warga(request):
    if request.method == 'POST':
        # Ambil data dari form HTML
        nama_ketik = request.POST.get('nama_pemohon')
        jenis_surat = request.POST.get('jenis_surat')
        keperluan = request.POST.get('keperluan')

        # 1. LOGIKA CARI WARGA (Case Insensitive)
        # Cari yang namanya Mirip (icontains) atau Pas (iexact)
        warga = Warga.objects.filter(nama_lengkap__iexact=nama_ketik).first()
        
        # Jika tidak ketemu yang pas, coba cari yang mengandung kata tersebut
        if not warga:
            warga = Warga.objects.filter(nama_lengkap__icontains=nama_ketik).first()

        if warga:
            # 2. Kalau warga ketemu, Simpan Surat
            LayananSurat.objects.create(
                pemohon=warga,  # Masukkan Object Warga, bukan teks
                jenis_surat=jenis_surat,
                keperluan=keperluan,
                status='Pending'
            )
            send_messages.success(request, f"Surat untuk {warga.nama_lengkap} berhasil diajukan.")
        else:
            # 3. Kalau tidak ketemu
            send_messages.error(request, f"Data warga atas nama '{nama_ketik}' tidak ditemukan. Mohon ketik nama sesuai KTP/Database.")

    return redirect('home')

def lapor_tamu_warga(request):
    if request.method == 'POST':
        nama_tamu = request.POST.get('nama_tamu')
        nama_tuan_rumah = request.POST.get('tuan_rumah')
        tgl_pulang = request.POST.get('tgl_pulang') or None
        foto = request.FILES.get('foto_ktp')

        # 1. LOGIKA CARI TUAN RUMAH
        tuan_rumah = Warga.objects.filter(nama_lengkap__iexact=nama_tuan_rumah).first()
        
        if not tuan_rumah:
            tuan_rumah = Warga.objects.filter(nama_lengkap__icontains=nama_tuan_rumah).first()

        if tuan_rumah:
            # 2. Simpan Data Tamu
            # Catatan: waktu_datang otomatis terisi sekarang karena (auto_now_add=True) di models.py
            BukuTamu.objects.create(
                nama_tamu=nama_tamu,
                mengunjungi_warga=tuan_rumah, # Masukkan Object Warga
                keperluan="Bertamu",
                waktu_pulang=tgl_pulang,
                foto_ktp_tamu=foto
            )
            send_messages.success(request, "Laporan tamu berhasil dikirim.")
        else:
            send_messages.error(request, f"Tuan Rumah '{nama_tuan_rumah}' tidak ditemukan di database.")

    return redirect('home')

def hapus_tamu(request, id_tamu):
    tamu = get_object_or_404(BukuTamu, id=id_tamu)
    tamu.delete()
    send_messages.success(request, "Data tamu berhasil dihapus/dibersihkan.")
    return redirect('dashboard')

def tanggapi_aduan(request, id_aduan):
    if request.method == 'POST':
        aduan = get_object_or_404(AduanWarga, id=id_aduan)
        tanggapan = request.POST.get('tanggapan_rt')
        
        # Simpan Tanggapan & Ubah Status
        aduan.tanggapan_rt = tanggapan
        aduan.status = 'Selesai'
        aduan.save()
        
        send_messages.success(request, "Aduan telah ditanggapi dan diselesaikan.")
        
    return redirect('dashboard')

