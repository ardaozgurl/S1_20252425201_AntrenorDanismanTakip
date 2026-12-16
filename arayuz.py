import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

from veritabani import VeriTabani
from modeller import Danisan, AgirlikEgzersizi, KardiyoEgzersizi


class Uygulama:

    def __init__(self, pencere):
        self.pencere = pencere
        self.pencere.title("Antrenör Danışan Takip")
        self.pencere.geometry("1000x640")

        # Veri tabanı bağlantısı (VeriTabani sınıfından bir nesne)
        self.vt = VeriTabani()

        # Listeden seçilen kayıtların id'leri (seçim yoksa None)
        self.secili_danisan_id = None
        self.secili_antrenman_id = None

        # Veri tabanından gelen satırları id'ye göre burada tutuyoruz
        self.danisan_kayitlari = {}
        self.antrenman_kayitlari = {}

        # Açılır listedeki yazı -> danışan id eşleşmesi
        self.danisan_secenekleri = {}

        # İki sekmeli pencere
        self.sekmeler = ttk.Notebook(self.pencere)
        self.sekmeler.pack(fill="both", expand=True, padx=10, pady=10)

        self.danisan_sekmesi = ttk.Frame(self.sekmeler)
        self.antrenman_sekmesi = ttk.Frame(self.sekmeler)
        self.sekmeler.add(self.danisan_sekmesi, text="  Danışanlar  ")
        self.sekmeler.add(self.antrenman_sekmesi, text="  Antrenmanlar  ")
        self.sekmeler.bind("<<NotebookTabChanged>>", self.sekme_degisti)

        self.danisan_sekmesini_olustur()
        self.antrenman_sekmesini_olustur()
        self.danisanlari_listele()

    # =========================================================
    # YARDIMCI METOTLAR
    # =========================================================
    def kutuyu_doldur(self, kutu, deger):
        kutu.delete(0, tk.END)
        if deger is not None:
            kutu.insert(0, str(deger))

    def sayiya_cevir(self, metin, alan_adi, tam_sayi):
        try:
            if tam_sayi:
                deger = int(metin)
            else:
                deger = float(metin.replace(",", "."))
        except ValueError:
            raise ValueError(alan_adi + " bir sayı olmalı!")
        if deger <= 0:
            raise ValueError(alan_adi + " 0'dan büyük olmalı!")
        return deger

    def sekme_degisti(self, olay):
        if self.sekmeler.index("current") == 1:
            self.antrenmanlari_listele()

    # =========================================================
    # 1. SEKME: DANIŞANLAR
    # =========================================================
    def danisan_sekmesini_olustur(self):
        form = ttk.LabelFrame(self.danisan_sekmesi, text="Danışan Bilgileri")
        form.pack(fill="x", padx=10, pady=10)

        ttk.Label(form, text="Ad Soyad:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.ad_soyad_kutusu = ttk.Entry(form, width=30)
        self.ad_soyad_kutusu.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(form, text="Yaş:").grid(row=0, column=2, padx=5, pady=5, sticky="w")
        self.yas_kutusu = ttk.Entry(form, width=10)
        self.yas_kutusu.grid(row=0, column=3, padx=5, pady=5, sticky="w")

        ttk.Label(form, text="Telefon:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.telefon_kutusu = ttk.Entry(form, width=30)
        self.telefon_kutusu.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(form, text="Hedef:").grid(row=1, column=2, padx=5, pady=5, sticky="w")
        self.hedef_kutusu = ttk.Entry(form, width=30)
        self.hedef_kutusu.grid(row=1, column=3, padx=5, pady=5)

        butonlar = ttk.Frame(self.danisan_sekmesi)
        butonlar.pack(fill="x", padx=10)
        ttk.Button(butonlar, text="Ekle", command=self.danisan_ekle_tikla).pack(side="left", padx=5)
        ttk.Button(butonlar, text="Güncelle", command=self.danisan_guncelle_tikla).pack(side="left", padx=5)
        ttk.Button(butonlar, text="Sil", command=self.danisan_sil_tikla).pack(side="left", padx=5)
        ttk.Button(butonlar, text="Temizle", command=self.danisan_formunu_temizle).pack(side="left", padx=5)

        sutunlar = ("id", "ad_soyad", "yas", "telefon", "hedef")
        basliklar = ["No", "Ad Soyad", "Yaş", "Telefon", "Hedef"]
        genislikler = [50, 220, 60, 140, 260]
        self.danisan_tablosu = ttk.Treeview(self.danisan_sekmesi, columns=sutunlar, show="headings")
        for i in range(len(sutunlar)):
            self.danisan_tablosu.heading(sutunlar[i], text=basliklar[i])
            self.danisan_tablosu.column(sutunlar[i], width=genislikler[i])
        self.danisan_tablosu.pack(fill="both", expand=True, padx=10, pady=10)
        self.danisan_tablosu.bind("<<TreeviewSelect>>", self.danisan_secildi)

    def danisanlari_listele(self):
        for satir_id in self.danisan_tablosu.get_children():
            self.danisan_tablosu.delete(satir_id)
        self.danisan_kayitlari = {}

        for satir in self.vt.danisanlari_getir():
            # satir = (id, ad_soyad, yas, telefon, hedef)
            self.danisan_kayitlari[satir[0]] = satir
            gorunen = (satir[0], satir[1], satir[2], satir[3] or "", satir[4] or "")
            self.danisan_tablosu.insert("", tk.END, iid=str(satir[0]), values=gorunen)

        self.danisan_listesini_guncelle()

    def danisan_formunu_oku(self, danisan_id):
        yas_metni = self.yas_kutusu.get().strip()
        if not yas_metni.isdigit():
            raise ValueError("Yaş bir tam sayı olmalı!")
        # Ad ve yaş kontrolünü Danisan sınıfının kendisi yapar
        return Danisan(danisan_id,
                       self.ad_soyad_kutusu.get().strip(),
                       int(yas_metni),
                       self.telefon_kutusu.get().strip(),
                       self.hedef_kutusu.get().strip())

    def danisan_ekle_tikla(self):
        try:
            danisan = self.danisan_formunu_oku(None)
            self.vt.danisan_ekle(danisan)
            messagebox.showinfo("Başarılı", "Danışan eklendi.")
            self.danisan_formunu_temizle()
            self.danisanlari_listele()
        except ValueError as hata:
            messagebox.showerror("Hatalı Giriş", str(hata))
        except Exception as hata:
            messagebox.showerror("Veri Tabanı Hatası", str(hata))

    def danisan_guncelle_tikla(self):
        if self.secili_danisan_id is None:
            messagebox.showwarning("Uyarı", "Önce listeden bir danışan seçin.")
            return
        try:
            danisan = self.danisan_formunu_oku(self.secili_danisan_id)
            self.vt.danisan_guncelle(danisan)
            messagebox.showinfo("Başarılı", "Danışan güncellendi.")
            self.danisan_formunu_temizle()
            self.danisanlari_listele()
        except ValueError as hata:
            messagebox.showerror("Hatalı Giriş", str(hata))
        except Exception as hata:
            messagebox.showerror("Veri Tabanı Hatası", str(hata))

    def danisan_sil_tikla(self):
        if self.secili_danisan_id is None:
            messagebox.showwarning("Uyarı", "Önce listeden bir danışan seçin.")
            return
        cevap = messagebox.askyesno("Silme Onayı",
                                    "Bu danışan ve tüm antrenmanları silinecek. Emin misiniz?")
        if cevap:
            try:
                self.vt.danisan_sil(self.secili_danisan_id)
                self.danisan_formunu_temizle()
                self.danisanlari_listele()
            except Exception as hata:
                messagebox.showerror("Veri Tabanı Hatası", str(hata))

    def danisan_secildi(self, olay):
        secim = self.danisan_tablosu.selection()
        if not secim:
            return
        satir = self.danisan_kayitlari[int(secim[0])]
        self.secili_danisan_id = satir[0]
        self.kutuyu_doldur(self.ad_soyad_kutusu, satir[1])
        self.kutuyu_doldur(self.yas_kutusu, satir[2])
        self.kutuyu_doldur(self.telefon_kutusu, satir[3])
        self.kutuyu_doldur(self.hedef_kutusu, satir[4])

    def danisan_formunu_temizle(self):
        for kutu in [self.ad_soyad_kutusu, self.yas_kutusu, self.telefon_kutusu, self.hedef_kutusu]:
            kutu.delete(0, tk.END)
        self.secili_danisan_id = None
        self.danisan_tablosu.selection_remove(self.danisan_tablosu.selection())

    # =========================================================
    # 2. SEKME: ANTRENMANLAR
    # =========================================================
    def antrenman_sekmesini_olustur(self):
        ust = ttk.Frame(self.antrenman_sekmesi)
        ust.pack(fill="x", padx=10, pady=(10, 0))
        ttk.Label(ust, text="Danışan seçin:").pack(side="left", padx=5)
        self.danisan_secim_kutusu = ttk.Combobox(ust, state="readonly", width=40)
        self.danisan_secim_kutusu.pack(side="left", padx=5)
        self.danisan_secim_kutusu.bind("<<ComboboxSelected>>", self.antrenman_danisani_degisti)

        form = ttk.LabelFrame(self.antrenman_sekmesi, text="Antrenman Bilgileri")
        form.pack(fill="x", padx=10, pady=10)

        ttk.Label(form, text="Tarih:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.tarih_kutusu = ttk.Entry(form, width=15)
        self.tarih_kutusu.grid(row=0, column=1, padx=5, pady=5, sticky="w")
        self.tarih_kutusu.insert(0, date.today().strftime("%d.%m.%Y"))

        ttk.Label(form, text="Egzersiz Adı:").grid(row=0, column=2, padx=5, pady=5, sticky="w")
        self.egzersiz_adi_kutusu = ttk.Entry(form, width=30)
        self.egzersiz_adi_kutusu.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(form, text="Tür:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.tur_secimi = tk.StringVar(value="agirlik")
        tur_cercevesi = ttk.Frame(form)
        tur_cercevesi.grid(row=1, column=1, columnspan=3, sticky="w")
        ttk.Radiobutton(tur_cercevesi, text="Ağırlık", variable=self.tur_secimi,
                        value="agirlik", command=self.tur_degisti).pack(side="left", padx=5)
        ttk.Radiobutton(tur_cercevesi, text="Kardiyo", variable=self.tur_secimi,
                        value="kardiyo", command=self.tur_degisti).pack(side="left", padx=5)

        # Ağırlık egzersizine özel kutular
        self.agirlik_cercevesi = ttk.Frame(form)
        self.agirlik_cercevesi.grid(row=2, column=0, columnspan=4, sticky="w", pady=5)
        ttk.Label(self.agirlik_cercevesi, text="Set:").pack(side="left", padx=5)
        self.set_kutusu = ttk.Entry(self.agirlik_cercevesi, width=8)
        self.set_kutusu.pack(side="left", padx=5)
        ttk.Label(self.agirlik_cercevesi, text="Tekrar:").pack(side="left", padx=5)
        self.tekrar_kutusu = ttk.Entry(self.agirlik_cercevesi, width=8)
        self.tekrar_kutusu.pack(side="left", padx=5)
        ttk.Label(self.agirlik_cercevesi, text="Kilo (kg):").pack(side="left", padx=5)
        self.kilo_kutusu = ttk.Entry(self.agirlik_cercevesi, width=8)
        self.kilo_kutusu.pack(side="left", padx=5)

        # Kardiyo egzersizine özel kutular
        self.kardiyo_cercevesi = ttk.Frame(form)
        self.kardiyo_cercevesi.grid(row=2, column=0, columnspan=4, sticky="w", pady=5)
        ttk.Label(self.kardiyo_cercevesi, text="Süre (dk):").pack(side="left", padx=5)
        self.sure_kutusu = ttk.Entry(self.kardiyo_cercevesi, width=8)
        self.sure_kutusu.pack(side="left", padx=5)
        ttk.Label(self.kardiyo_cercevesi, text="Mesafe (km):").pack(side="left", padx=5)
        self.mesafe_kutusu = ttk.Entry(self.kardiyo_cercevesi, width=8)
        self.mesafe_kutusu.pack(side="left", padx=5)
        self.kardiyo_cercevesi.grid_remove()   # başta ağırlık seçili, kardiyo gizli

        butonlar = ttk.Frame(self.antrenman_sekmesi)
        butonlar.pack(fill="x", padx=10)
        ttk.Button(butonlar, text="Ekle", command=self.antrenman_ekle_tikla).pack(side="left", padx=5)
        ttk.Button(butonlar, text="Güncelle", command=self.antrenman_guncelle_tikla).pack(side="left", padx=5)
        ttk.Button(butonlar, text="Sil", command=self.antrenman_sil_tikla).pack(side="left", padx=5)
        ttk.Button(butonlar, text="Temizle", command=self.antrenman_formunu_temizle).pack(side="left", padx=5)

        self.toplam_hacim_etiketi = ttk.Label(self.antrenman_sekmesi, text="Toplam hacim: 0",
                                              font=("Arial", 11, "bold"))
        self.toplam_hacim_etiketi.pack(side="bottom", anchor="e", padx=15, pady=(0, 10))

        sutunlar = ("id", "tarih", "egzersiz", "tur", "detay", "hacim")
        basliklar = ["No", "Tarih", "Egzersiz", "Tür", "Detay", "Hacim"]
        genislikler = [50, 100, 180, 90, 280, 100]
        self.antrenman_tablosu = ttk.Treeview(self.antrenman_sekmesi, columns=sutunlar, show="headings")
        for i in range(len(sutunlar)):
            self.antrenman_tablosu.heading(sutunlar[i], text=basliklar[i])
            self.antrenman_tablosu.column(sutunlar[i], width=genislikler[i])
        self.antrenman_tablosu.pack(fill="both", expand=True, padx=10, pady=10)
        self.antrenman_tablosu.bind("<<TreeviewSelect>>", self.antrenman_secildi)

    def tur_degisti(self):
        if self.tur_secimi.get() == "agirlik":
            self.kardiyo_cercevesi.grid_remove()
            self.agirlik_cercevesi.grid()
        else:
            self.agirlik_cercevesi.grid_remove()
            self.kardiyo_cercevesi.grid()

    def danisan_listesini_guncelle(self):
        eski_secim = self.danisan_secim_kutusu.get()
        self.danisan_secenekleri = {}
        for satir in self.danisan_kayitlari.values():
            yazi = satir[1] + " (No: " + str(satir[0]) + ")"
            self.danisan_secenekleri[yazi] = satir[0]
        self.danisan_secim_kutusu["values"] = list(self.danisan_secenekleri.keys())
        if eski_secim in self.danisan_secenekleri:
            self.danisan_secim_kutusu.set(eski_secim)
        else:
            self.danisan_secim_kutusu.set("")

    def secili_danisanin_id(self):
        return self.danisan_secenekleri.get(self.danisan_secim_kutusu.get())

    def antrenman_danisani_degisti(self, olay):
        self.antrenman_formunu_temizle()
        self.antrenmanlari_listele()

    def satirdan_nesne_olustur(self, satir):
        # satir = (id, danisan_id, tarih, egzersiz_adi, tur, set, tekrar, kilo, sure, mesafe)
        if satir[4] == "agirlik":
            return AgirlikEgzersizi(satir[0], satir[1], satir[2], satir[3], satir[5], satir[6], satir[7])
        else:
            return KardiyoEgzersizi(satir[0], satir[1], satir[2], satir[3], satir[8], satir[9])

    def antrenmanlari_listele(self):
        for satir_id in self.antrenman_tablosu.get_children():
            self.antrenman_tablosu.delete(satir_id)
        self.antrenman_kayitlari = {}

        danisan_id = self.secili_danisanin_id()
        if danisan_id is None:
            self.toplam_hacim_etiketi.config(text="Toplam hacim: 0")
            return

        toplam_hacim = 0
        for satir in self.vt.antrenmanlari_getir(danisan_id):
            self.antrenman_kayitlari[satir[0]] = satir
            egzersiz = self.satirdan_nesne_olustur(satir)
            hacim = egzersiz.hacim_hesapla()   # türüne göre farklı hesaplanır (polimorfizm)
            toplam_hacim = toplam_hacim + hacim

            if satir[4] == "agirlik":
                tur_yazisi = "Ağırlık"
                detay = str(satir[5]) + " set x " + str(satir[6]) + " tekrar x " + str(satir[7]) + " kg"
            else:
                tur_yazisi = "Kardiyo"
                detay = str(satir[8]) + " dk, " + str(satir[9]) + " km"

            self.antrenman_tablosu.insert("", tk.END, iid=str(satir[0]),
                                          values=(satir[0], satir[2], satir[3], tur_yazisi, detay, round(hacim, 1)))

        self.toplam_hacim_etiketi.config(text="Toplam hacim: " + str(round(toplam_hacim, 1)))

    def antrenman_formunu_oku(self, antrenman_id):
        danisan_id = self.secili_danisanin_id()
        if danisan_id is None:
            raise ValueError("Önce yukarıdan bir danışan seçin!")

        tarih = self.tarih_kutusu.get().strip()
        if tarih == "":
            raise ValueError("Tarih boş olamaz!")
        egzersiz_adi = self.egzersiz_adi_kutusu.get().strip()

        # Hangi nesnenin oluşacağına seçili türe göre karar veriyoruz
        if self.tur_secimi.get() == "agirlik":
            set_sayisi = self.sayiya_cevir(self.set_kutusu.get(), "Set sayısı", True)
            tekrar = self.sayiya_cevir(self.tekrar_kutusu.get(), "Tekrar", True)
            kilo = self.sayiya_cevir(self.kilo_kutusu.get(), "Kilo", False)
            return AgirlikEgzersizi(antrenman_id, danisan_id, tarih, egzersiz_adi, set_sayisi, tekrar, kilo)
        else:
            sure = self.sayiya_cevir(self.sure_kutusu.get(), "Süre", True)
            mesafe = self.sayiya_cevir(self.mesafe_kutusu.get(), "Mesafe", False)
            return KardiyoEgzersizi(antrenman_id, danisan_id, tarih, egzersiz_adi, sure, mesafe)

    def antrenman_ekle_tikla(self):
        try:
            egzersiz = self.antrenman_formunu_oku(None)
            self.vt.antrenman_ekle(egzersiz)
            messagebox.showinfo("Başarılı", "Antrenman eklendi.")
            self.antrenman_formunu_temizle()
            self.antrenmanlari_listele()
        except ValueError as hata:
            messagebox.showerror("Hatalı Giriş", str(hata))
        except Exception as hata:
            messagebox.showerror("Veri Tabanı Hatası", str(hata))

    def antrenman_guncelle_tikla(self):
        if self.secili_antrenman_id is None:
            messagebox.showwarning("Uyarı", "Önce listeden bir antrenman seçin.")
            return
        try:
            egzersiz = self.antrenman_formunu_oku(self.secili_antrenman_id)
            self.vt.antrenman_guncelle(egzersiz)
            messagebox.showinfo("Başarılı", "Antrenman güncellendi.")
            self.antrenman_formunu_temizle()
            self.antrenmanlari_listele()
        except ValueError as hata:
            messagebox.showerror("Hatalı Giriş", str(hata))
        except Exception as hata:
            messagebox.showerror("Veri Tabanı Hatası", str(hata))

    def antrenman_sil_tikla(self):
        if self.secili_antrenman_id is None:
            messagebox.showwarning("Uyarı", "Önce listeden bir antrenman seçin.")
            return
        if messagebox.askyesno("Silme Onayı", "Bu antrenman silinecek. Emin misiniz?"):
            try:
                self.vt.antrenman_sil(self.secili_antrenman_id)
                self.antrenman_formunu_temizle()
                self.antrenmanlari_listele()
            except Exception as hata:
                messagebox.showerror("Veri Tabanı Hatası", str(hata))

    def antrenman_secildi(self, olay):
        secim = self.antrenman_tablosu.selection()
        if not secim:
            return
        satir = self.antrenman_kayitlari[int(secim[0])]
        self.secili_antrenman_id = satir[0]
        self.kutuyu_doldur(self.tarih_kutusu, satir[2])
        self.kutuyu_doldur(self.egzersiz_adi_kutusu, satir[3])
        self.tur_secimi.set(satir[4])
        self.tur_degisti()
        self.kutuyu_doldur(self.set_kutusu, satir[5])
        self.kutuyu_doldur(self.tekrar_kutusu, satir[6])
        self.kutuyu_doldur(self.kilo_kutusu, satir[7])
        self.kutuyu_doldur(self.sure_kutusu, satir[8])
        self.kutuyu_doldur(self.mesafe_kutusu, satir[9])

    def antrenman_formunu_temizle(self):
        for kutu in [self.egzersiz_adi_kutusu, self.set_kutusu, self.tekrar_kutusu,
                     self.kilo_kutusu, self.sure_kutusu, self.mesafe_kutusu]:
            kutu.delete(0, tk.END)
        self.kutuyu_doldur(self.tarih_kutusu, date.today().strftime("%d.%m.%Y"))
        self.tur_secimi.set("agirlik")
        self.tur_degisti()
        self.secili_antrenman_id = None
        self.antrenman_tablosu.selection_remove(self.antrenman_tablosu.selection())