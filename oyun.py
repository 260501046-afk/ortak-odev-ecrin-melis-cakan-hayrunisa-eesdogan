puan1 = 0
puan2 = 0

sayi = int(input("Oyuncu 2, gizli bir sayı yaz: "))
for i in range(30):
    print()

tahmin = int(input("Oyuncu 1, tahmin et: "))
while tahmin != sayi:
    tahmin = int(input("Yanlış, tekrar dene: "))
print("Doğru!")
puan1 = puan1 + 1
