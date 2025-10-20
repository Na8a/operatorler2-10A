import random
operator=["+", "-", "*", "/"]
operator=random.sample(operator,3)
sayi=()


soru=str(random.randint)
print(type(soru))

soru=random.randint(1,10),operator[0],random.randint(1,10),operator[1],random.randint(1,10),operator[2]
cevap=input("cevabınızı girin")

ayirici=""
soru=ayirici.join(soru)
print(soru)

sonuc=eval(soru[sayi])
print(sonuc)
if sonuc==cevap:
    print("tebrikler doğru cevap")
else:
    print(f"yanlış cevap, doğru cevap {sonuc} olacaktı")
