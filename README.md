# Youdemy

Youdemy, Flask tabanlı bir çevrimiçi eğitim platformu örneğidir. Bu proje, öğrenci, öğretmen ve yönetici rollerini destekler; kurs oluşturma, video ekleme, kurs satın alma ve bildirim gönderme gibi özellikleri içerir.

## Özellikler

- Kullanıcı kimlik doğrulama ve kayıt
- Google OAuth ile giriş desteği (opsiyonel)
- Öğrenci ve öğretmen rollerine göre farklı kullanım senaryoları
- Öğretmenler için:
  - Kurs oluşturma
  - Konu (section) ve video yönetimi
  - Kurs görünürlüğü değiştirme
  - Öğrencilere bildirim gönderme
- Öğrenciler için:
  - Kayıtlı kurs listesi
  - Kurs satın alma ve iade simülasyonu
  - Video izleme
  - Profil güncelleme
  - Bildirimleri görüntüleme
- Yönetici paneli:
  - Tüm kullanıcıları ve kursları görüntüleme
  - Kullanıcı onaylama
  - Kullanıcı banlama
- SQLite veri tabanı ile kolay geliştirme ve taşınabilirlik

## Proje Yapısı

- `run.py`: Uygulamayı başlatır
- `config.py`: Ortam değişkenleri ve yapılandırma ayarları
- `requirements.txt`: Python bağımlılıkları
- `app/`
  - `__init__.py`: Flask uygulamasının oluşturulması
  - `extensions.py`: Uzantıların başlatılması (SQLAlchemy, LoginManager, OAuth)
  - `forms.py`: WTForms tabanlı form sınıfları
  - `models/`: Veritabanı modelleri
  - `routes/`: Blueprint tabanlı route dosyaları
  - `static/`: CSS, JS ve resimler
  - `templates/`: Jinja2 şablonları
  - `utils/`: Yardımcı fonksiyonlar ve dekoratörler

## Gereksinimler

- Python 3.8 veya üzeri
- `pip` paket yöneticisi

## Kurulum

1. Proje dizinine geçin:

```powershell
cd "C:\Users\FERHAT KARA\OneDrive\Masaüstü\web programlama\youdemy    (python)"
```

2. Sanal ortam oluşturun ve aktifleştirin:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Gerekli paketleri yükleyin:

```powershell
pip install -r requirements.txt
```

## Ortam Değişkenleri

Proje, `.env` dosyasından yapılandırma okur. Aşağıdaki değişkenleri ayarlayabilirsiniz:

```env
SECRET_KEY=degistir-bunu
DATABASE_URL=sqlite:///youdemy.db
GOOGLE_CLIENT_ID=...
GOOGLE_CLIENT_SECRET=...
GOOGLE_DISCOVERY_URL=https://accounts.google.com/.well-known/openid-configuration
```

- `SECRET_KEY`: CSRF koruması ve oturum güvenliği için gereklidir.
- `DATABASE_URL`: Varsayılan olarak `sqlite:///youdemy.db` kullanılır.
- `GOOGLE_CLIENT_ID` ve `GOOGLE_CLIENT_SECRET`: Google OAuth girişini etkinleştirir.

## Çalıştırma

Sanal ortam aktifleştirildikten sonra projeyi çalıştırmak için:

```powershell
python run.py
```

Varsayılan olarak uygulama `http://127.0.0.1:5000` adresinde çalışır.

## Veritabanı ve Başlangıç Yönetici Hesabı

Uygulama başlatıldığında, `app.create_app()` içinde veritabanı tabloları otomatik olarak oluşturulur ve `seed_admin()` fonksiyonu çalışır. Eğer `admin` adlı kullanıcı yoksa aşağıdaki yönetici kullanıcı eklenir:

- Kullanıcı adı: `admin`
- Email: `admin@youdemy.local`
- Şifre: `admin123`

> Not: Bu bilgi yalnızca geliştirme ortamı içindir. Üretimde güçlü bir şifre ve güvenli bir yapılandırma kullanın.

## Kullanım

### Öğrenci
- Kayıt olabilir, ders satın alabilir ve video izleyebilir.
- Profil bilgilerini güncelleyebilir.
- Bildirimleri görüntüleyebilir.
- Ücretli dersler için iade talebinde bulunabilir.

### Öğretmen
- Yeni dersler oluşturabilir.
- Derslere konu ve video ekleyebilir.
- Ders, konu ve video görünürlüğünü yönetebilir.
- Kayıtlı öğrencilere bildirim gönderebilir.

### Yönetici
- Tüm kullanıcıları ve kursları listeleyebilir.
- Öğretmen kaydı bekleyen kullanıcıları onaylayabilir.
- Kullanıcıları banlayabilir.

## Özelleştirme

- `app/models/` içindeki modelleri genişleterek kurs, kullanıcı ve ilerleme mantığını zenginleştirebilirsiniz.
- `app/routes/` içindeki route'ları düzenleyerek yeni iş akışları ekleyebilirsiniz.
- `app/templates/` dizinindeki HTML şablonlarını değiştirerek kullanıcı arayüzünü iyileştirebilirsiniz.

## Geliştirme Notları

- Uygulama `Flask`, `Flask-Login`, `Flask-SQLAlchemy`, `Flask-WTF`, `Authlib` gibi kütüphaneleri kullanır.
- YouTube URL'lerinden video kimliğini alan bir yardımcı fonksiyon bulunmaktadır.
- Google OAuth yalnızca gerekli ortam değişkenleri sağlanırsa kaydedilir.

## Sık Karşılaşılan Sorunlar

- `InvalidTokenError`, `google` OAuth yapılandırması eksik olduğunda oluşabilir. Bu durumda `.env` dosyanızdaki `GOOGLE_CLIENT_ID` ve `GOOGLE_CLIENT_SECRET` değerlerini kontrol edin.
- `sqlite` dosyası yeniden oluşturulmak istenirse `youdemy.db` silindikten sonra uygulama tekrar başlatılabilir.

## Lisans

Bu proje eğitim amaçlı hazırlanmıştır. Kendi kullanımınıza göre uyarlayabilir ve geliştirebilirsiniz.
