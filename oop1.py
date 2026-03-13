#class arabanın özelliklerini ya da eylemlerini
#sınıf isimleri büyük harfle başlar,Türkçe olmaz boşluk olmaz
#bütün sınıfların2 bölümü olur özellikleri ve olayları
#BÖYLE BİR KOD VERİLİR HANGİSİ CLASS DİYE FELAN SORULUR!!!!
class Araba:#sınıf
    def __init__(self,marka,model,renk,hiz):#özellik tanımlarken kullanılan standart fonksiyon,attributes,özellik,features
        self.marka=marka
        self.model=model
        self.renk=renk
        self.hiz=hiz
        self.calisiyormu=False
    def hareket(self):#olay,behawors,method
        if not self.calisiyormu:
            print(f"{self.marka},{self.model} model,{self.renk} renkli araç çalıştırıldı")
        else:
            print(f"{self.marka} zaten çalışıyor")
    def bilgiver(self):
        durum="Çalışıyor" if not self.calisiyormu else "Duruyor"
        print(f"{self.marka},{self.model}, {self.renk} renk, Azami Hızı {self.hiz} olan aracın durumu: {durum}")