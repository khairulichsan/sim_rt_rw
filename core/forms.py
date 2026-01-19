from django import forms
from .models import Warga, AduanWarga, DataRumah, Berita, Agenda, ProgramBansos, Kendaraan, MutasiWarga, JadwalRonda

class WargaForm(forms.ModelForm):
    class Meta:
        model = Warga
        fields = '__all__' # Cara cepat: Tampilkan SEMUA field
        exclude = ['user', 'is_active'] # Kecuali field user dan status aktif
        
        widgets = {
            'tanggal_lahir': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'alamat_rumah': forms.Select(attrs={'class': 'form-select'}),
            # Tambahkan class form-control untuk semua input text agar rapi
            'nik': forms.TextInput(attrs={'class': 'form-control'}),
            'no_kk': forms.TextInput(attrs={'class': 'form-control'}),
            'nama_lengkap': forms.TextInput(attrs={'class': 'form-control'}),
            'nama_kepala_keluarga': forms.TextInput(attrs={'class': 'form-control'}),
            'tempat_lahir': forms.TextInput(attrs={'class': 'form-control'}),
            'jenis_pekerjaan': forms.TextInput(attrs={'class': 'form-control'}),
            'nama_ayah': forms.TextInput(attrs={'class': 'form-control'}),
            'nama_ibu': forms.TextInput(attrs={'class': 'form-control'}),
            'no_paspor': forms.TextInput(attrs={'class': 'form-control'}),
            'no_kitas_kitap': forms.TextInput(attrs={'class': 'form-control'}),
            'no_hp': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '08xxx'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@contoh.com'}),
            
            # Dropdown
            'jenis_kelamin': forms.Select(attrs={'class': 'form-select'}),
            'agama': forms.Select(attrs={'class': 'form-select'}),
            'pendidikan': forms.Select(attrs={'class': 'form-select'}),
            'status_perkawinan': forms.Select(attrs={'class': 'form-select'}),
            'status_hubungan_dalam_keluarga': forms.Select(attrs={'class': 'form-select'}),
            'kewarganegaraan': forms.Select(attrs={'class': 'form-select'}),
            'nama_kepala_keluarga': forms.TextInput(attrs={'class': 'form-control'}),
        
        }

class AduanPublicForm(forms.ModelForm):
    class Meta:
        model = AduanWarga
        fields = ['pelapor', 'judul', 'isi_aduan', 'foto_bukti', 'kategori']
        widgets = {
            'pelapor': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nama Lengkap Anda'}),
            'judul': forms.TextInput(attrs={'class': 'form-control'}),
            'isi_aduan': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'kategori': forms.Select(attrs={'class': 'form-select'}),
            'foto_bukti': forms.FileInput(attrs={'class': 'form-control'}),
        }

class RumahForm(forms.ModelForm):
    class Meta:
        model = DataRumah
        fields = '__all__'
        widgets = {
            'alamat_jalan': forms.TextInput(attrs={'class': 'form-control'}),
            'nomor_rumah': forms.TextInput(attrs={'class': 'form-control'}),
            'blok': forms.TextInput(attrs={'class': 'form-control'}),
            'rt': forms.TextInput(attrs={'class': 'form-control'}),
            'rw': forms.TextInput(attrs={'class': 'form-control'}),
            'desa_kelurahan': forms.TextInput(attrs={'class': 'form-control'}),
            'kecamatan': forms.TextInput(attrs={'class': 'form-control'}),
            'kabupaten_kota': forms.TextInput(attrs={'class': 'form-control'}),
            'provinsi': forms.TextInput(attrs={'class': 'form-control'}),
            'kodepos': forms.TextInput(attrs={'class': 'form-control'}),
            'status_rumah': forms.Select(attrs={'class': 'form-select'}),
            'foto_rumah': forms.FileInput(attrs={'class': 'form-control'}),
            
            # UBAH INI: Pakai CheckboxSelectMultiple biar bisa centang banyak
            'penghuni': forms.CheckboxSelectMultiple(), 
        }

class BeritaForm(forms.ModelForm):
    class Meta:
        model = Berita
        fields = ['judul', 'kategori', 'konten', 'gambar_utama'] # Penulis otomatis admin
        widgets = {
            'judul': forms.TextInput(attrs={'class': 'form-control'}),
            'kategori': forms.Select(attrs={'class': 'form-select'}),
            'konten': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'gambar_utama': forms.FileInput(attrs={'class': 'form-control'}),
        }

class AgendaForm(forms.ModelForm):
    class Meta:
        model = Agenda
        fields = '__all__'
        widgets = {
            'nama_acara': forms.TextInput(attrs={'class': 'form-control'}),
            'tanggal': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'lokasi': forms.TextInput(attrs={'class': 'form-control'}),
            'deskripsi': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'foto_poster': forms.FileInput(attrs={'class': 'form-control'}),
        }

class BansosForm(forms.ModelForm):
    class Meta:
        model = ProgramBansos
        fields = '__all__'
        widgets = {
            'nama_program': forms.TextInput(attrs={'class': 'form-control'}),
            'keterangan': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'kuota': forms.NumberInput(attrs={'class': 'form-control'}),
            'tanggal_mulai': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            
            # UBAH INI JUGA:
            'penerima': forms.CheckboxSelectMultiple(),
        }

class KendaraanForm(forms.ModelForm):
    class Meta:
        model = Kendaraan
        fields = '__all__'
        widgets = {
            'pemilik': forms.Select(attrs={'class': 'form-select'}),
            'jenis': forms.Select(attrs={'class': 'form-select'}),
            'merk': forms.TextInput(attrs={'class': 'form-control'}),
            'plat_nomor': forms.TextInput(attrs={'class': 'form-control'}),
            'foto_kendaraan': forms.FileInput(attrs={'class': 'form-control'}),
        }

class MutasiForm(forms.ModelForm):
    class Meta:
        model = MutasiWarga
        fields = '__all__'
        widgets = {
            'warga': forms.Select(attrs={'class': 'form-select'}),
            'jenis_mutasi': forms.Select(attrs={'class': 'form-select'}),
            'tanggal_mutasi': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'keterangan': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'file_pendukung': forms.FileInput(attrs={'class': 'form-control'}),
        }

class JadwalRondaForm(forms.ModelForm):
    class Meta:
        model = JadwalRonda
        fields = ['tanggal', 'petugas', 'catatan_kejadian']
        widgets = {
            'tanggal': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            # Gunakan Checkbox agar mudah memilih banyak petugas
            'petugas': forms.CheckboxSelectMultiple(),
            'catatan_kejadian': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }