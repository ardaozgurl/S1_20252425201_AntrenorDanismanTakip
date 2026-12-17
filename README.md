# Antrenör Danışan Takip

MBP 207 Görsel Programlama – Dönem Sonu Projesi (Section 1, bireysel)

## Öğrenci

| Ad Soyad | Öğrenci No | Section | GitHub Kullanıcı Adı |
|---|---|---|---|
| Arda Özgür | 20252425201 | 1 | ardaozgurl |

## Görev Dağılımı

Proje bireyseldir, tüm görevler bana aittir.

| Dosya | İçerik | Sorumlu |
|---|---|---|
| `modeller.py` | `Danisan`, `Egzersiz`, `AgirlikEgzersizi`, `KardiyoEgzersizi` sınıfları | Arda Özgür |
| `veritabani.py` | `VeriTabani` sınıfı (tablo oluşturma ve tüm CRUD işlemleri) | Arda Özgür |
| `veritabani.sql` | Tablo tasarımı, örnek veriler, temel sorgular | Arda Özgür (YZ destekli, bkz. beyan) |
| `arayuz.py`, `main.py` | Tkinter arayüzü | Arda Özgür (YZ destekli, bkz. beyan) |

## Projenin Amacı

Kişisel antrenörlerin danışanlarını ve onlara yaptırdığı antrenmanları kaydedip takip edebileceği bir masaüstü uygulamasıdır. Egzersizler ağırlık ve kardiyo olmak üzere iki türe ayrılır. Program, her antrenmanın **hacmini** türüne göre otomatik olarak hesaplar:

- **Ağırlık:** set × tekrar × kilo
- **Kardiyo:** süre (dk) × mesafe (km)

## Özellikler

- Danışan ekleme, listeleme, güncelleme ve silme
- Danışana göre antrenman ekleme, listeleme, güncelleme ve silme
- Seçilen türe göre değişen form (ağırlık / kardiyo)
- Her antrenman için hacim hesabı ve danışanın toplam hacmi
- Girdi doğrulama ve anlamlı hata mesajları (yaş 10–100 arası, ad en az 3 karakter, egzersiz adı boş olamaz, sayısal alanlar sayı olmalı)
- Bir danışan silindiğinde ona ait antrenmanlar da otomatik silinir (`ON DELETE CASCADE`)

## Kullanılan Teknolojiler

- **Dil:** Python 3.13
- **GUI modülü:** Tkinter (ttk)
- **Veri tabanı:** SQLite (`sqlite3` modülü)

## Proje Yapısı

```
kod/
├── main.py            → Programı başlatır
├── arayuz.py          → Tkinter arayüzü (2 sekme: Danışanlar, Antrenmanlar)
├── modeller.py        → Model / iş mantığı sınıfları
├── veritabani.py      → VeriTabani sınıfı (tüm SQL işlemleri)
├── antrenor.db        → SQLite veri tabanı dosyası (örnek verili)
└── requirements.txt
```

## OOP Yapısı

- **Kalıtım:** `Egzersiz` ebeveyn sınıftır. `AgirlikEgzersizi` ve `KardiyoEgzersizi` bu sınıftan türer ve ortak bilgileri `super().__init__()` ile alır.
- **Kapsülleme:** `Danisan` sınıfında `ad_soyad` ve `yas`, `Egzersiz` sınıfında `egzersiz_adi` alanları `@property` ve setter ile korunur. Geçersiz değerlerde `ValueError` fırlatılır.
- **Çok biçimlilik (polimorfizm):** `hacim_hesapla()` metodu iki alt sınıfta da override edilmiştir. Aynı çağrı, nesnenin türüne göre farklı hesap yapar.
- **Katmanlı yapı:** Arayüz SQL çalıştırmaz. Tüm veri tabanı işlemleri `VeriTabani` sınıfı üzerinden yapılır.

## Veri Tabanı

İki tablo vardır:

- **danisanlar:** id, ad_soyad, yas, telefon, hedef
- **antrenmanlar:** id, danisan_id, tarih, egzersiz_adi, tur, set_sayisi, tekrar, kilo, sure_dakika, mesafe_km

`antrenmanlar.danisan_id` sütunu, `danisanlar.id` sütununa **foreign key** ile bağlıdır. Tüm sorgular parametreli (`?`) yazılmıştır. Tablo oluşturma kodları, örnek veriler ve temel sorgular `veritabani.sql` dosyasındadır.

## Kurulum ve Çalıştırma

1. Python 3.10 veya üzeri yüklü olmalıdır.
2. `kod` klasörünü PyCharm ile açın.
3. Harici kütüphane gerekmez (`requirements.txt` dosyasına bakınız).
4. `main.py` dosyasına sağ tıklayıp **Run 'main'** deyin.

`antrenor.db` dosyası bulunamazsa program ilk açılışta tabloları kendisi oluşturur.

## GitHub Deposu

https://github.com/ardaozgurl/S1_20252425201_AntrenorDanismanTakip

## Yapay Zekâ Kullanım Beyanı

Kullanılan araç: **Claude (Anthropic)**

| Kısım | Yapay zekâ kullanımı |
|---|---|
| `arayuz.py`, `main.py` | Arayüz kodu Claude tarafından yazılmıştır (yönergeye göre serbest). |
| `veritabani.sql` ve `veritabani.py` içindeki SQL ifadeleri | Tablo tasarımı ve SQL sorguları Claude yardımıyla hazırlanmıştır. |
| `modeller.py`, `veritabani.py` (Python sınıfları ve metotları) | Sınıfları, metotları, kalıtımı ve doğrulamaları kendim yazdım. Claude'u; sınıf, `@property`, kalıtım ve `sqlite3` kavramlarını projeyle ilgisi olmayan örneklerle (kütüphane/kitap örneği) öğrenmek için kullandım. Yazdığım kodda hata çıktığında Claude hatanın hangi satırda olduğunu ve nedenini açıkladı, düzeltmeleri kendim yaptım. |
| `README.md` | Taslak Claude ile hazırlanmış, içeriği tarafımdan kontrol edilmiştir. |
| Diğer | PyCharm–GitHub kurulumu için Claude'dan yardım alınmıştır. |