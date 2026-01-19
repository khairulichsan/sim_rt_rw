from django.contrib import admin
from .models import *

# Konfigurasi Tampilan Admin
class WargaAdmin(admin.ModelAdmin):
    # Sesuaikan dengan field baru di models.py
    list_display = ('nama_lengkap', 'nik', 'jenis_kelamin', 'status_hubungan_dalam_keluarga', 'is_active')
    
    # HAPUS 'status_covid' dan GANTI 'profesi' jadi 'jenis_pekerjaan'
    list_filter = ('status_ekonomi', 'jenis_pekerjaan', 'agama', 'pendidikan') 
    
    search_fields = ('nama_lengkap', 'nik')

class KeuanganAdmin(admin.ModelAdmin):
    list_display = ('tanggal', 'tipe', 'nominal', 'keterangan')
    list_filter = ('tipe', 'tanggal')

class SuratAdmin(admin.ModelAdmin):
    list_display = ('pemohon', 'jenis_surat', 'status', 'tanggal_request')
    list_filter = ('status', 'jenis_surat')

# Mendaftarkan Semua Model
admin.site.register(DataRumah)
admin.site.register(Warga, WargaAdmin)
admin.site.register(BukuTamu)        # Sekarang ini tidak akan error lagi
admin.site.register(MutasiWarga)     # Tambahan
admin.site.register(Kendaraan)       # Tambahan
admin.site.register(ProgramBansos)   # Tambahan
admin.site.register(LayananSurat, SuratAdmin)
admin.site.register(JadwalRonda)
admin.site.register(AduanWarga)
admin.site.register(Berita)
admin.site.register(Agenda)
admin.site.register(Galeri)
admin.site.register(KasRT, KeuanganAdmin)
admin.site.register(TagihanIuran)
admin.site.register(PembayaranIuran)