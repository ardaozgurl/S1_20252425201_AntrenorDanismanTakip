class Danisan:

    def __init__(self, id, ad_soyad, yas, telefon, hedef):
        self.id = id
        self.ad_soyad = ad_soyad
        self.yas = yas
        self.telefon = telefon
        self.hedef = hedef

    @property
    def yas(self):
        return self.__yas

    @yas.setter
    def yas(self, yeni_deger):
        if yeni_deger < 10 or yeni_deger > 100:
            raise ValueError("Yas 10 ile 100 arasinda olmali")
        self.__yas = yeni_deger

    @property
    def ad_soyad(self):
        return self.__ad_soyad

    @ad_soyad.setter
    def ad_soyad(self, yeni_deger):
        if len(yeni_deger)  < 3:
            raise ValueError("Ad soyad en az 3 karakter olmali")
        self.__ad_soyad = yeni_deger


class Egzersiz:
    def __init__(self, id, danisan_id, tarih, egzersiz_adi):
        self.id = id
        self.danisan_id = danisan_id
        self.tarih = tarih
        self.egzersiz_adi = egzersiz_adi

    @property
    def egzersiz_adi(self):
        return self.__egzersiz_adi

    @egzersiz_adi.setter
    def egzersiz_adi(self, yeni_deger):
        if yeni_deger.strip() == "":
            raise ValueError("Egzersiz adi bos olamaz")
        self.__egzersiz_adi = yeni_deger

    def hacim_hesapla(self):
        return 0


class AgirlikEgzersizi(Egzersiz):

    def __init__(self, id, danisan_id, tarih, egzersiz_adi, set_sayisi, tekrar, kilo):
        super().__init__(id, danisan_id, tarih, egzersiz_adi)
        self.set_sayisi = set_sayisi
        self.tekrar = tekrar
        self.kilo = kilo

    def hacim_hesapla(self):
        return self.set_sayisi * self.tekrar * self.kilo


class KardiyoEgzersizi(Egzersiz):

    def __init__(self, id, danisan_id, tarih, egzersiz_adi, sure_dakika, mesafe_km):
        super().__init__(id, danisan_id, tarih, egzersiz_adi)
        self.sure_dakika = sure_dakika
        self.mesafe_km = mesafe_km

    def hacim_hesapla(self):
        return self.sure_dakika * self.mesafe_km