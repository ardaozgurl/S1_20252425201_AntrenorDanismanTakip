import sqlite3


class VeriTabani:
   def __init__(self, dosya_adi="antrenor.db"):
        self.baglanti = sqlite3.connect(dosya_adi)
        self.imlec = self.baglanti.cursor()
        self.imlec.execute("PRAGMA foreign_keys = ON")
        self.tablolari_olustur()

   def tablolari_olustur(self):
        self.imlec.execute("""
        CREATE TABLE IF NOT EXISTS danisanlar (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            ad_soyad    TEXT    NOT NULL,
            yas         INTEGER NOT NULL,
            telefon     TEXT,
            hedef       TEXT
        )
        """)
        self.imlec.execute("""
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
        )
        """)
        self.baglanti.commit()