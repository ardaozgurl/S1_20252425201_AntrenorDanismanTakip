-- =========================================
-- Antrenör Danışan Takip - Veri Tabanı (SQLite)
-- =========================================

PRAGMA foreign_keys = ON;

-- 1. TABLO: danisanlar
CREATE TABLE IF NOT EXISTS danisanlar (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    ad_soyad    TEXT    NOT NULL,
    yas         INTEGER NOT NULL,
    telefon     TEXT,
    hedef       TEXT
);

-- 2. TABLO: antrenmanlar
-- tur = 'agirlik' ise set_sayisi, tekrar, kilo dolu
-- tur = 'kardiyo' ise sure_dakika, mesafe_km dolu
CREATE TABLE IF NOT EXISTS antrenmanlar (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    danisan_id    INTEGER NOT NULL,
    tarih         TEXT    NOT NULL,
    egzersiz_adi  TEXT    NOT NULL,
    tur           TEXT    NOT NULL CHECK (tur IN ('agirlik', 'kardiyo')),
    set_sayisi    INTEGER,
    tekrar        INTEGER,
    kilo          REAL,
    sure_dakika   INTEGER,
    mesafe_km     REAL,
    FOREIGN KEY (danisan_id) REFERENCES danisanlar(id) ON DELETE CASCADE
);

-- ÖRNEK VERİLER
INSERT INTO danisanlar (ad_soyad, yas, telefon, hedef) VALUES
    ('Mehmet Kaya', 24, '05321112233', 'Kas kazanmak'),
    ('Zeynep Demir', 31, '05334445566', 'Kilo vermek'),
    ('Can Yıldız', 19, '05357778899', 'Kondisyon');

INSERT INTO antrenmanlar (danisan_id, tarih, egzersiz_adi, tur, set_sayisi, tekrar, kilo, sure_dakika, mesafe_km) VALUES
    (1, '10.12.2026', 'Bench Press', 'agirlik', 4, 10, 60, NULL, NULL),
    (1, '10.12.2026', 'Squat',       'agirlik', 4, 8,  80, NULL, NULL),
    (2, '11.12.2026', 'Koşu Bandı',  'kardiyo', NULL, NULL, NULL, 30, 4.5),
    (3, '12.12.2026', 'Bisiklet',    'kardiyo', NULL, NULL, NULL, 45, 15);

-- UYGULAMANIN KULLANDIĞI SORGULAR (? = Python'dan gelen değer)
-- INSERT INTO danisanlar (ad_soyad, yas, telefon, hedef) VALUES (?, ?, ?, ?);
-- SELECT * FROM danisanlar ORDER BY ad_soyad;
-- UPDATE danisanlar SET ad_soyad = ?, yas = ?, telefon = ?, hedef = ? WHERE id = ?;
-- DELETE FROM danisanlar WHERE id = ?;
-- INSERT INTO antrenmanlar (danisan_id, tarih, egzersiz_adi, tur, set_sayisi, tekrar, kilo, sure_dakika, mesafe_km) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);
-- SELECT * FROM antrenmanlar WHERE danisan_id = ? ORDER BY tarih;
-- UPDATE antrenmanlar SET tarih = ?, egzersiz_adi = ?, tur = ?, set_sayisi = ?, tekrar = ?, kilo = ?, sure_dakika = ?, mesafe_km = ? WHERE id = ?;
-- DELETE FROM antrenmanlar WHERE id = ?;