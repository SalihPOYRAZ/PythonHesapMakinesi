
# print("Hesap Makinesi Uygulamasına Hoşgeldiniz")
# try:
#     islem = input("İstediğiniz işlemi yaptırabilirsiniz örnek: 2+2 = 4 gibi :" + " ")
#     sonuc = eval(islem)
#     print("Sonuç: " + str(sonuc))
# except:
#     print("Hatalı işlem yaptınız lütfen tekrar deneyiniz")

while True:
    islem= input("İstediğiniz işlemi yaptırabilirsiniz örnek: 2+2 gibi : Çıkmak için q tuşuna basabilirsiniz : " + " ")

    if islem.lower() == 'q':
        print("Hesap makinesi uygulamasından çıkılıyor...")
        break
    try:
        sonuc = eval(islem) 
        print("Sonuç: " + str(sonuc))
    except:
        print("Hatalı işlem yaptınız lütfen tekrar deneyiniz")
    