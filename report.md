# Not Yönetim Uygulaması Raporu

## 1. Proje Tanımı
Bu proje, kullanıcıların kişisel notlarını güvenli bir şekilde oluşturup, düzenleyip, görüntüleyebildiği ve silebildiği basit bir web uygulamasıdır. Flask tabanlı olarak geliştirilmiş olup, her kullanıcının kendi verilerine erişebilmesi için kimlik doğrulama ve yetkilendirme mekanizmaları içerir.

## 2. Kullanılan Teknolojiler

- `Python`
- `Flask`
- `Flask-SQLAlchemy`
- `Flask-Login`
- `Werkzeug`
- `SQLite`
- `Jinja2` templating

## 3. Hangi Problemleri Çözüyor

- Kullanıcı bazlı not yönetimi
- Güvenli kullanıcı kaydı ve girişi
- Yetkisiz kullanıcıların diğer kullanıcı notlarına erişimini engelleme
- Notların kalıcı biçimde saklanması
- CRUD (Create, Read, Update, Delete) işlemlerinin web üzerinden yapılabilmesi

## 4. Nasıl Çözüyor

- `Flask`: HTTP isteklerini işler, rota yönetimi sağlar ve HTML şablonlarını render eder.
- `Flask-SQLAlchemy`: Veritabanı işlemlerini Python sınıflarıyla eşleştirir, veritabanı sorgularını kolaylaştırır ve not/veri ilişkisini yönetir.
- `Flask-Login`: Kullanıcı oturum yönetimini sağlar, giriş yapmış kullanıcı bilgisini `current_user` ile erişilebilir hale getirir, korumalı sayfalar için `@login_required` dekoratörünü kullanır.
- `Werkzeug`: Kullanıcı şifrelerini `generate_password_hash` ve `check_password_hash` ile güvenli şekilde hashler.
- `SQLite`: Basit ve dosya tabanlı bir veritabanı kullanarak notları kalıcı olarak saklar. `instance/notes.db` içinde depolanır.
- `Jinja2`: HTML şablonlarıyla dinamik sayfa oluşturmayı sağlar; uygulama içindeki kullanıcı verilerini ve not listesini görünüme aktarır.

## 5. Genel Mimari

### 5.1. Katmanlar

1. **Sunum Katmanı (Frontend)**
   - `templates/` klasöründeki HTML dosyaları kullanıcı arayüzünü oluşturur.
   - `base.html`, `dashboard.html`, `edit.html`, `login.html`, `register.html`, `index.html` gibi sayfalar render edilir.

2. **Uygulama Katmanı (Backend)**
   - `app.py` içinde rota tanımlamaları, form verisi alınması, iş kuralları ve yönlendirmeler vardır.
   - `@app.route(...)` ile URL son noktaları tanımlanır.

3. **Veri Katmanı**
   - `User` ve `Note` modelleri `SQLAlchemy` ile tanımlanır.
   - `User` ile `Note` arasında bire-çok ilişki (`one-to-many`) vardır.
   - Veritabanı bağlantısı `sqlite:///notes.db` olarak yapılandırılmıştır.

### 5.2. Veri Akışı

- Kullanıcı kayıt formu gönderdiğinde `register()` fonksiyonu çalışır, kullanıcı adı kontrol edilir, şifre hashlenir ve yeni kullanıcı veritabanına kaydedilir.
- Kullanıcı giriş formu gönderdiğinde `login()` fonksiyonu kullanıcıyı doğrular ve başarılıysa oturum açar.
- `dashboard()` fonksiyonu, girişli kullanıcıya ait notları veritabanından filtreleyerek getirir.
- Yeni not ekleme sırasında `new_note()` form verisini alır, `Note` nesnesi oluşturur ve `current_user` ile ilişkilendirir.
- Not düzenleme/silme işlemlerinde `note.author != current_user` kontrolü ile başka kullanıcının notuna müdahale edilmesi engellenir.

### 5.3. Güvenlik ve Yetkilendirme

- Giriş gerektiren rotalar `@login_required` ile korunur.
- Her not işlemi için ilgili notun sahibi kontrol edilir; değilse `403 Forbidden` döndürülür.
- Parolalar `scrypt` metodu ile hashlenir; düz metin parolalar veritabanında tutulmaz.

## 6. Dosya Yapısı

- `app.py` - ana uygulama, modeller ve rotalar
- `requirements.txt` - bağımlılıklar
- `README.md` - proje açıklaması ve kullanım talimatları
- `templates/` - HTML şablonları
- `instance/` - SQLite veritabanı dosyasının bulunduğu dizin

## 7. Kullanım

1. Sanal ortam oluştur
2. `pip install -r requirements.txt`
3. `python app.py`
4. `http://127.0.0.1:5000` adresinden uygulamaya eriş
