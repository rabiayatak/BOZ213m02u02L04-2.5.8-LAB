#m02u02L03 (Anagram)
str_1 = input("Enter the first string: ")
str_2 = input("Enter the second string: ")

# 1. Boşlukları kaldırıyoruz
str_1 = str_1.replace(" ", "")
str_2 = str_2.replace(" ", "")

# 2. Tüm harfleri büyük harfe çeviriyoruz
str_1 = str_1.upper()
str_2 = str_2.upper()

# 3. Stringleri listeye dönüştürüyoruz
liste_1 = list(str_1)
liste_2 = list(str_2)

# 4. Listeleri alfabetik olarak sıralıyoruz
liste_1.sort()
liste_2.sort()

# 5. Sıralanmış liste öğelerini tekrar string olarak birleştiriyoruz
yeni_str_1 = "".join(liste_1)
yeni_str_2 = "".join(liste_2)

# 6. İki boş string anagram sayılmadığı için uzunluğu da kontrol edip karşılaştırıyoruz
if len(yeni_str_1) > 0 and yeni_str_1 == yeni_str_2:
    print("Anagram")
else:
    print("Anagram değil...")
