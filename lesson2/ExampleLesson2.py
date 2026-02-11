# --- STRING
#--- INTEGER
# --- FLOAT
# --- Boolean

name = "Python dersi "
age = 18
price = 19.99
telebed_irm_i = True


# number1 = 10
# number2 = 20
#
# result = number1 + number2
# result1 = number2 - number1
# result2 = number1 * number2
# result3 = number1 / number2
# result4 = number2 // number1
#
# print(f""" Neticeler
# Toplama {result}
# Chixma {result1}
# Vurma {result2}
# Bolme tamli {result3}
# Tam Bolunme {result4}
# """)


# --- Logical operator
#
# number = 10
# number1 = 15
#
# result = number > number1
# print(result)
# result = number < number1
# print(result)
# result = number >= number1
# print(result)

# metn = "SALAM PYTHON".casefold()
# print(metn)
# # result = len(metn) > 8
# # print(f"Cavab {result}")
#
# telebenin_neticesi = 95
# imtahan_bali = 90
# telebedir = True
#
# result_telebe = telebenin_neticesi > imtahan_bali
#
# result_common = imtahan_bali < telebenin_neticesi or not telebedir
#
# print(result_common)
# print(telebedir)
# print(not telebedir)
#
# print(not result_telebe)
#
#
# ad = input("Salam adinizi daxil edin : ")
# age = int(input("Salam yashinizi daxil edin : "))
#
#
# print("Adiniz ->",ad,"-dir",age,"<- Yash")
# print(f"Sizin daxil etdiyiniz ad {ad}-dir")
# print(f"Sizz {ad} daxil etmisiniz ve yash {age} -dur")
#
# adlanma = input("Salam adinizi ve soyadinizi daxil edin").split()[0]
# print(adlanma)


# yash_heddi = 18
# mushterinin_yashi = int(input("Yashinizi daxil edin : "))
# valideyniledirmi = True
#
# # if mushterinin_yashi > yash_heddi:
# #     print("Siz Kinoya gede bilersiniz")
# # else:
# #     print("Siz Kinoya gede bilmersiniz")
#
# if mushterinin_yashi > yash_heddi and valideyniledirmi:
#     print("Siz daxil ola bilersiniz valideyniniz yaninizdadir")
# else:
#     print("Siz daxil ola bilmersiniz")

# telebenin_bali = int(input("Zehmet olmazsa balinizi daxil edin : "))
#
# # if telebenin_bali > 90 and telebenin_bali < 100:
# if   90 < telebenin_bali < 100:
#     print("Sizin Baliniz A-dir")
# elif 89 >= telebenin_bali > 80:
#     print("Sizin Baliniz B-dir")
# elif 79 >= telebenin_bali > 70:
#     print("Sizin Baliniz C-dir")
# elif 69 >= telebenin_bali > 60:
#     print("Sizin Baliniz D-dir")
# elif 59 >= telebenin_bali > 50:
#     print("Sizin Baliniz E-dir")
# else:
#     print("Siz imtahandan kesildiniz ")
# print("Sizin baliniz ", telebenin_bali)
#
#
#
# daxilde_olan_ad = "Huseyn"
# kenardan_gelen = input("Xahish edirem adi daxil edin")
#
# if kenardan_gelen.casefold() == daxilde_olan_ad.casefold():
#     print("Mushterinin daxil etdiyi ile eynidir")
# else:
#     print("Mushterinin daxil etdiyi eyni deyil")

# password = "python1234"
# login_name = "Human"
# #
# mushterinin_daxil_etdiyi_shifre = input("Xahish edirem shifrenizi daxil edin : ")
# mushterinin_daxil_etdiyi_ad = input("Xahish edirem adinizi daxil edin : ")

#
# if password.lower() == mushterinin_daxil_etdiyi_shifre.lower():
#     print("Shifre dogrudur ")
#     if mushterinin_daxil_etdiyi_ad.casefold() == login_name.casefold():
#         print("Siz daxil ola bilersiniz ")
#     else:
#         print("Sizin adiniz yalnishdir")
# else:
#     print("Shifre dogru deyil  ")


number = 10
number += 2 # number = number + 2
print(number)
number -= 2 # number = number - 2
print(number)
number *= 2 # number = number * 2
print(number)
number /=2 # number = number / 2
print(number)
number //= 2 # number = number // 2
print(number)
number %= 2 # number = number % 2
print(number)



# for salam in range (1,21):
#     if salam == 9:
#         continue
#     if salam == 11:
#         break
#     print(salam)
#
#
# total_price = 0
#
# for i in range(1,50):
#     total_price += 2
#
#     print(total_price)
#
#
# mushterinin_verdiyi_deyer = int(input("Deyeri yaz : "))
#
# for i in range(1,mushterinin_verdiyi_deyer):
#     if i % 2 == 0:
#         print("Cut ededler",i)
#     else:
#         print("Tek ededler",i)
#

# import  random
# can = 3
#
# guest_number = random.randint(1,101)
# print("Random eded ",guest_number)
#
#
# while  :
#     miushterinin_reqemi = int(input("Texmin etdiyiniz reqemi daxil edin"))
#     if miushterinin_reqemi == guest_number :
#         print("Texmini tapdiniz ")
#         break
#     else:
#         print("Texmini tapa bilmediniz ")
#         can-=1
#
#     print("Caniniz " + str(can))


mushteri_sorgusu = input("Xahish edirik sorgunuzu daxil edin : ")

if "spam" in mushteri_sorgusu and "restrict" in mushteri_sorgusu:
    print("Sizin gonderdiyiniz sorgu qadagan edilib")
else:
    print("Siz sorgu gonderdiniz ")





