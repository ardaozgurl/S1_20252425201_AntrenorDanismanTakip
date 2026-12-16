import sqlite3
from modeller import AgirlikEgzersizi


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

   def danisan_ekle(self, danisan):
        self.imlec.execute(
                "INSERT INTO danisanlar (ad_soyad, yas, telefon, hedef) VALUES (?, ?, ?, ?)",
                (danisan.ad_soyad, danisan.yas, danisan.telefon, danisan.hedef)
            )
        self.baglanti.commit()

   def danisanlari_getir(self):
        self.imlec.execute("SELECT * FROM danisanlar ORDER BY ad_soyad")
        return self.imlec.fetchall()

   def danisan_guncelle(self, danisan):
       self.imlec.execute(
           "UPDATE danisanlar SET ad_soyad = ?, yas = ?, telefon = ?, hedef = ? WHERE id = ?",
           (danisan.ad_soyad, danisan.yas, danisan.telefon, danisan.hedef, danisan.id)
       )
       self.baglanti.commit()

   def danisan_sil(self, danisan_id):
       self.imlec.execute("DELETE FROM danisanlar WHERE id = ?", (danisan_id,))
       self.baglanti.commit()

   def antrenman_ekle(self, egzersiz):
       if isinstance(egzersiz, AgirlikEgzersizi):
           self.imlec.execute(
               "INSERT INTO antrenmanlar (danisan_id, tarih, egzersiz_adi, tur, set_sayisi, tekrar, kilo, sure_dakika, mesafe_km) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
               (egzersiz.danisan_id, egzersiz.tarih, egzersiz.egzersiz_adi, "agirlik", egzersiz.set_sayisi, egzersiz.tekrar, egzersiz.kilo, None, None)
           )
       else:
           self.imlec.execute(
               "INSERT INTO antrenmanlar (danisan_id, tarih, egzersiz_adi, tur, set_sayisi, tekrar, kilo, sure_dakika, mesafe_km) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
               (egzersiz.danisan_id, egzersiz.tarih, egzersiz.egzersiz_adi, "kardiyo", None, None, None, egzersiz.sure_dakika, egzersiz.mesafe_km)
           )
       self.baglanti.commit()

   def antrenmanlari_getir(self, danisan_id):
       self.imlec.execute("SELECT * FROM antrenmanlar WHERE danisan_id = ? ORDER BY tarih", (danisan_id,))
       return self.imlec.fetchall()

   def antrenman_sil(self, antrenman_id):
       self.imlec.execute("DELETE FROM antrenmanlar WHERE id = ?", (antrenman_id,))
       self.baglanti.commit()

   def antrenman_guncelle(self, egzersiz):
       if isinstance(egzersiz, AgirlikEgzersizi):
           self.imlec.execute(
               "UPDATE antrenmanlar SET danisan_id = ?, tarih = ?, egzersiz_adi = ?, tur = ?, set_sayisi = ?, tekrar = ?, kilo = ?, sure_dakika = ?, mesafe_km = ? WHERE id = ?",
               (egzersiz.danisan_id, egzersiz.tarih, egzersiz.egzersiz_adi, "agirlik", egzersiz.set_sayisi, egzersiz.tekrar, egzersiz.kilo, None, None, egzersiz.id)
           )
       else:
           self.imlec.execute(
               "UPDATE antrenmanlar SET danisan_id = ?, tarih = ?, egzersiz_adi = ?, tur = ?, set_sayisi = ?, tekrar = ?, kilo = ?, sure_dakika = ?, mesafe_km = ? WHERE id = ?",
               (egzersiz.danisan_id, egzersiz.tarih, egzersiz.egzersiz_adi, "kardiyo", None, None, None, egzersiz.sure_dakika, egzersiz.mesafe_km, egzersiz.id)
           )
       self.baglanti.commit()