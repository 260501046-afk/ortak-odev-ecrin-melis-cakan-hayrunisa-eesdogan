puan1 = 0
puan2 = 0

sayi = int(input("Oyuncu 2, gizli bir sayı yaz: "))
for i in range(30):
    print()

tahmin = int(input("Oyuncu 1, tahmin et: "))
while tahmin != sayi:
    tahmin = int(input("Yanlış, tekrar dene: "))
print("Doğru!")
for i in range(1, 4):
    print("Oyuncu 2:", i, "x 5 kaç?")
    cevap = int(input())
    if cevap == i * 5:
        print("Doğru")
        puan2 = puan2 + 1
    else:
        print("Yanlış")
for i in range(1, 4):
    print("Oyuncu 1:", i, "x 5 kaç?")
    cevap = int(input())
    if cevap == i * 5:
        print("Doğru")
        puan1 = puan1 + 1
    else:
        print("Yanlış")
    print("Oyuncu 1:", puan1)
print("Oyuncu 2:", puan2)

if puan1 > puan2:
    print("Oyuncu 1 kazandı")
elif puan2 > puan1:
    print("Oyuncu 2 kazandı")
else:
    print("Berabere")
