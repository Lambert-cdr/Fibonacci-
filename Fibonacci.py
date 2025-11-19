

def fibonacci(y):
    z = [0,1]
    sayac = 0
    for m in z:
        z.append(z[sayac] + z[sayac + 1])
        if y == z[sayac + 2]:
            break
        elif y < z[sayac + 2]:
            z.remove(z[sayac + 2])
            break

                   
        sayac = 1 + sayac

    return z 


x = int(input("Lütfen bir sayı giriniz(en az 2'den büyük olmalı):"))

if x <= 2:
    print("Lütfen 2 den büyük bir sayı giriniz!")
else:
    print(fibonacci(x))

