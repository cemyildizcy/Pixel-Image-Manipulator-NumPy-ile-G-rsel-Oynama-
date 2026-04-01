import numpy as np

print("=== PIXEL IMAGE MANIPULATOR ===\n")

# 5x5 boyutunda, 0 ile 255 piksel değerleri (gri tonlama) arasında,
# rastgele sayılardan oluşan temsili bir görsel (matris) oluşturuluyor.
image=np.random.randint(0,256, (5,5))

print("Orijinal Görsel:")
print(image)

# Oluşturulan bu matrisin (görselin) şekli (boyutları), 
# en düşük/yüksek piksel (parlaklık) değerleri ve 
# ortalama parlaklık bilgileri gibi istatistikleri alınır.
print("\nShape:",image.shape)
print("Min:",image.min())
print("Max:",image.max())
print("Ortalama:",image.mean())

# Numpy yayınlama (broadcasting) özelliği kullanılarak, tek bir hareketle
# görseldeki tüm piksellerin değerine 50 eklenip parlaklık artırılır.
bright=image+50
print("\nParlaklık Artırılmış:")
print(bright)

# Görselin negatifini (ters renklerini) elde etmek için 
# maksimum piksel değeri olan 255'ten, piksellerin mevcut değeri çıkarılır.
# Bu sayede koyu pikseller açılır, açık pikseller koyulaşır.
negative=255-image
print("\nNegative Image:")
print(negative)

# Matrisin tam ortasındaki (3. satır, 3. sütun; ki bu Python'da [2,2] indeksidir)
# piksele erişilip değeri 255 (tam beyaz) yapılarak manuel müdahale edilir.
image[2,2]=255
print("\nOrtadaki pixel değiştirildi:")
print(image)

# Orijinal görsel dizisinden, yatayda ve dikeyde belirli alanlar kesilerek (dilimleme - slicing)
# sadece ortadaki alan alınır (böylece kısmi kırpma/crop işlemi uygulanır).
crop=image[1:4,1:4]
print("\nCrop edilmiş alan:")
print(crop)

# Eşikleme (Thresholding) tekniği ile, değeri 100'den büyük olan pikseller 255 (beyaz),
# küçük veya eşit olanlar ise 0 (siyah) yapılarak şekil yüksek kontrastlı (ikili/binary) renk formatına getirilir.
threshold=np.where(image>100,255,0)
print("\nThreshold uygulanmış:")
print(threshold)

# Matriste yer alan her bir yatay satır dizisinin
# ortalama parlaklık değeri (axis=1 yatayı temsil eder) alınır.
print("\nSatır ortalamaları:",image.mean(axis=1))

# Matristeki her bir dikey sütunun veri bütününü inceleyerek
# (axis=0 dikeyi temsil eder) sütun bazında parlaklık ortalamaları alınır.
print("Sütun ortalamaları:",image.mean(axis=0))