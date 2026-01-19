"""
URL configuration for sim_rt_rw project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from core import views # Import views yang baru kita buat
from django.contrib.auth import views as auth_views

# --- TAMBAHAN PENTING ---
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Halaman Dashboard Admin
    # 1. Halaman Depan
    path('', views.portal_warga, name='home'),
    
    # 2. Login & Logout Custom
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),

    # 3. Dashboard Admin
    path('dashboard/', views.dashboard_admin, name='dashboard'),
    
    # Halaman Utama (Portal Warga)
    path('', views.portal_warga, name='home'),

    path('warga/tambah/', views.tambah_warga, name='tambah_warga'),
    path('warga/edit/<int:id_warga>/', views.edit_warga, name='edit_warga'),
    path('warga/hapus/<int:id_warga>/', views.hapus_warga, name='hapus_warga'),
    path('berita/<slug:slug_berita>/', views.detail_berita, name='detail_berita'),
    path('transaksi/tambah/', views.tambah_transaksi, name='tambah_transaksi'),
path('surat/update/<int:id_surat>/<str:status_baru>/', views.update_status_surat, name='update_status_surat'),
path('tambah/rumah/', views.tambah_rumah, name='tambah_rumah'),
    path('tambah/berita/', views.tambah_berita, name='tambah_berita'),
    path('tambah/agenda/', views.tambah_agenda, name='tambah_agenda'),
    path('tambah/bansos/', views.tambah_bansos, name='tambah_bansos'),
    path('tambah/kendaraan/', views.tambah_kendaraan, name='tambah_kendaraan'),
    path('tambah/mutasi/', views.tambah_mutasi, name='tambah_mutasi'),
    path('warga/surat/', views.tambah_surat_warga, name='tambah_surat_warga'),
    path('warga/tamu/', views.lapor_tamu_warga, name='lapor_tamu_warga'),
    path('hapus/tamu/<int:id_tamu>/', views.hapus_tamu, name='hapus_tamu'),
    path('aduan/tanggapi/<int:id_aduan>/', views.tanggapi_aduan, name='tanggapi_aduan'),
    path('edit/rumah/<int:id_rumah>/', views.edit_rumah, name='edit_rumah'),
    

    
]

# --- LOGIKA AGAR GAMBAR MUNCUL ---
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)