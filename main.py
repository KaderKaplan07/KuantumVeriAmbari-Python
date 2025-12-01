import random
import time
from abc import ABC, abstractmethod

# ==========================================
# 1. ÖZEL HATA SINIFI (CUSTOM EXCEPTION)
# ==========================================
class KuantumCokusuException(Exception):
    def __init__(self, patlayan_nesne_id):
        self.message = f"KRİTİK HATA! {patlayan_nesne_id} kimlikli nesne çöktü! Kuantum dengesi bozuldu."
        super().__init__(self.message)

# ==========================================
# 2. ARAYÜZ (INTERFACE)
# Python'da Interface olmadığı için Abstract Class gibi tanımlıyoruz.
# ==========================================
class IKritik(ABC):
    @abstractmethod
    def acil_durum_sogutmasi(self):
        pass

# ==========================================
# 3. SOYUT SINIF (ABSTRACT CLASS)
# ==========================================
class KuantumNesnesi(ABC):
    def __init__(self, nesne_id, tehlike_seviyesi, baslangic_stabilite):
        self.id = nesne_id
        self.tehlike_seviyesi = tehlike_seviyesi
        # Kapsülleme için önüne _ koyuyoruz (Convention)
        self._stabilite = 0 
        self.stabilite = baslangic_stabilite  # Setter'ı tetiklemek için atama yapıyoruz

    # --- KAPSÜLLEME (ENCAPSULATION) ---
    # Python'da getter/setter '@property' ile yapılır.
    
    @property
    def stabilite(self):
        return self._stabilite

    @stabilite.setter
    def stabilite(self, value):
        if value > 100:
            self._stabilite = 100
        elif value <= 0:
            self._stabilite = 0
            # Hata fırlatma
            raise KuantumCokusuException(self.id)
        else:
            self._stabilite = value

    # Soyut Metot
    @abstractmethod
    def analiz_et(self):
        pass

    def durum_bilgisi(self):
        return f"ID: {self.id} | Stabilite: %{self.stabilite:.1f} | Tehlike: {self.tehlike_seviyesi}"

# ==========================================
# 4. SOMUT SINIFLAR (CONCRETE CLASSES)
# ==========================================

# Sınıf 1: Veri Paketi
class VeriPaketi(KuantumNesnesi):
    def __init__(self, nesne_id, stabilite):
        super().__init__(nesne_id, 1, stabilite) # Tehlike seviyesi 1

    def analiz_et(self):
        # Stabilite property olduğu için direkt -= yapabiliriz, setter çalışır.
        self.stabilite -= 5
        print(f"[VeriPaketi] Veri içeriği okundu. (Kalan: {self.stabilite})")

# Sınıf 2: Karanlık Madde (Çoklu Kalıtım: Hem Nesne Hem IKritik)
class KaranlikMadde(KuantumNesnesi, IKritik):
    def __init__(self, nesne_id, stabilite):
        super().__init__(nesne_id, 5, stabilite) # Tehlike seviyesi 5

    def analiz_et(self):
        self.stabilite -= 15
        print(f"[KaranlikMadde] Analiz tamamlandı. (Kalan: {self.stabilite})")

    def acil_durum_sogutmasi(self):
        try:
            self.stabilite += 50 # Otomatik 100 kontrolü yapılır
            print(f"[SOGUTMA] Karanlık madde soğutuldu. Yeni Stabilite: {self.stabilite}")
        except KuantumCokusuException:
            pass # Soğuturken patlama olmaz ama exception yapısı gereği try-catch koyduk

# Sınıf 3: Anti Madde
class AntiMadde(KuantumNesnesi, IKritik):
    def __init__(self, nesne_id, stabilite):
        super().__init__(nesne_id, 9, stabilite) # Tehlike seviyesi 9

    def analiz_et(self):
        self.stabilite -= 25
        print("Evrenin dokusu titriyor...")
        print(f"[AntiMadde] Çok riskli analiz yapıldı! (Kalan: {self.stabilite})")

    def acil_durum_sogutmasi(self):
        try:
            self.stabilite += 50
            print(f"[SOGUTMA] Anti-Madde stabilize edildi. Yeni Stabilite: {self.stabilite}")
        except KuantumCokusuException:
            pass

# ==========================================
# 5. ANA PROGRAM (MAIN LOOP)
# ==========================================
def main():
    envanter = [] # Python listesi (Generic List gibi davranır)
    sayac = 1
    
    print("--- OMEGA SEKTÖRÜ KUANTUM VERİ AMBARI (PYTHON) ---")

    while True:
        try:
            print("\n=== KONTROL PANELİ ===")
            print("1. Yeni Nesne Ekle")
            print("2. Envanteri Listele")
            print("3. Analiz Et")
            print("4. Soğutma Yap")
            print("5. Çıkış")
            secim = input("Seçiminiz: ")

            if secim == "1":
                tur = random.randint(1, 3)
                yeni_nesne = None
                baslangic_stab = random.randint(50, 90)
                yeni_id = f"NESNE-{sayac}"

                if tur == 1:
                    yeni_nesne = VeriPaketi(yeni_id, baslangic_stab)
                elif tur == 2:
                    yeni_nesne = KaranlikMadde(yeni_id, baslangic_stab)
                else:
                    yeni_nesne = AntiMadde(yeni_id, baslangic_stab)
                
                envanter.append(yeni_nesne)
                # type(nesne).__name__ sınıf adını verir
                print(f"[SİSTEM] Eklendi: {yeni_nesne.id} ({type(yeni_nesne).__name__})")
                sayac += 1

            elif secim == "2":
                print("\n--- ENVANTER ---")
                if not envanter:
                    print("Depo boş.")
                for nesne in envanter:
                    print(nesne.durum_bilgisi())

            elif secim == "3":
                analiz_id = input("Analiz ID: ")
                # Python'da 'next' ile arama yapmak (LINQ FirstOrDefault gibi)
                bulunan = next((x for x in envanter if x.id == analiz_id), None)

                if bulunan:
                    bulunan.analiz_et() # Hata fırlatabilir!
                else:
                    print("Bulunamadı.")

            elif secim == "4":
                sogutma_id = input("Soğutma ID: ")
                sogutulacak = next((x for x in envanter if x.id == sogutma_id), None)

                if sogutulacak:
                    # Type Checking: isinstance metodu
                    if isinstance(sogutulacak, IKritik):
                        sogutulacak.acil_durum_sogutmasi()
                    else:
                        print("HATA: Bu nesne soğutulamaz!")
                else:
                    print("Bulunamadı.")

            elif secim == "5":
                print("Çıkış yapılıyor...")
                break
            
            else:
                print("Geçersiz işlem.")

        except KuantumCokusuException as ex:
            print("\n" + "*"*40)
            print("SİSTEM ÇÖKTÜ! (PYTHON EDITION)")
            print(f"SEBEP: {ex}")
            print("*"*40 + "\n")
            break # Döngüyü kır
        except Exception as e:
            print(f"Beklenmedik Hata: {e}")

if __name__ == "__main__":
    main()