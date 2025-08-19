
#İki sayının toplamını,çıkarımını,bölmesini,modunu hesaplayan programı yazınız
"""
sayi1=(int)(input("1.Sayıyı Giriniz:"))
sayi2=(int)(input("2.Sayıyı Giriniz:"))
toplam=sayi1+sayi2
cikarma=sayi1-sayi2
bolme=sayi1/sayi2
mod=sayi1%sayi2
print("Toplam:",toplam)
print("Çıkarma:",cikarma)
print("Bölme:",bolme)
print("Mod Alma:",mod)
"""

#Ortalama 50'den büyükse "GEÇTİ",değilse "Kaldı" çıktısını veren program
"""
sinav1=(int)(input("1.Sınav Sonucunu Giriniz:"))
sinav2=(int)(input("2.Sınav Sonucunu Giriniz:"))
ort=(sinav1+sinav2)/2
if(ort>=50):
    print("Geçti")
else:
    print("Kaldı")
"""

#Kullanıcının yaşının ehliyete uygunluğunu hesaplama
"""
yas=(int)(input("Yaş Giriniz:"))
if(yas>=18):
    print("Ehliyet alabilirsiniz.")
else:
    print("Ehliyet alamazsınız")
"""

#İndirimli fiyat hesaplama
"""
fiyat=(float)(input("Ürün Fiyatı Giriniz:"))
yuzde=(int)(input("Yüzde Giriniz:"))
indirimliSonuc=fiyat-(fiyat*(yuzde/100))
print("Sonuc:",indirimliSonuc)
"""
"""
#true ve false değişkenleriyle and or not operatorlerini kullanma

a=True
b=False

#AND Operatoru
print("a and b:", a and b)
print("a and True:",a and True)
print("b and False:",b and False)

#OR Operatoru
print("a or b:",a or b)
print("a or True:",a or True)
print("a or False:",a or False)
print("b or True",b or True)

#NOT Operatoru
print("not a:",not a)
print("not b:",not b)
"""
