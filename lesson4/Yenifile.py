from example.ExampleFiles import telebeler

# age = int(input("Yashinizi daxil edin :"))

# if age > 18:
#     print("Yashiniz boyukdur")
# else:
#     print("Yashiniz kichikdir")
#
# name = input("Adinizi daxil edin : ")
# age = int(input("Yashinizi daxil edin : "))
#
# def salam_de(ad,age):
#     return f"Salam, {ad} , Yash {age}"
#     # print("Salam ",ad)
#
#
# print(salam_de(name,age))
#
#
# reqemler = [1,2,3,4,5]
#
# def tapmaq(axtardigimiz_reqem):
#     if axtardigimiz_reqem > len(reqemler):
#         print("reqemler uzundur")
#     else:
#         print("reqemlerden kichikdir")
#
#     return "Siz reqemi qeyd etdiniz"
#
# print(tapmaq(4))


# mehsul = {
#
#     "alma" : {"qiymet" : 20 , "cheki" : 3.4,"stok": 12 },
#     "armud" : {"qiymet" : 12 , "cheki" : 4.4,"stok": 11 },
#     "nar" : {"qiymet" : 32 , "cheki" : 5.4,"stok": 10 },
#     "banan" : {"qiymet" : 11 , "cheki" : 6.4,"stok": 3 },
#     "heyva" : {"qiymet" : 16 , "cheki" : 8.4,"stok": 9 }
# }
#
# stok_melumati = {}
# for adlar, info  in mehsul.items():
#     if info["stok"] > 5 :
#        stok_melumati[adlar] = info["cheki"],info["qiymet"]
#
# print(stok_melumati)

#
# mushteri_daxil_edecek = int(input("musher daxil edeceyi qiymet : "))
#
#
# def mehsulda_axtarish(kenardan_gelen_mehsul_tipi,kenardan_gelen):
#     stokdaki_melumat = {}
#     for mehsulun_adi, mehsulun_infosu in kenardan_gelen_mehsul_tipi.items():
#
#         if mehsulun_infosu["qiymet"] > kenardan_gelen:
#             stokdaki_melumat[mehsulun_adi] = mehsulun_infosu
#
#
#     if stokdaki_melumat == {}:
#         return "Stokda mehsul yoxdur"
# #
# #     return stokdaki_melumat
# #
# #
# # print(mehsulda_axtarish(mehsul,mushteri_daxil_edecek))
#
#
#
#
#
# telebeler1 = [
#     {"name" : "Murad", "skills" : ["Java","Python","Django"], "adress" : "Baku", "age" : 27, "grade" : 66},
#     {"name" : "Kenan", "skills" : ["Python","NodeJs"], "adress" : "Baku", "age" : 20, "grade" : 55},
#     {"name" : "Nurlan", "skills" : ["Java","Python","NodeJs"], "adress" : "Sumgait", "age" : 19, "grade" : 82},
#     {"name" : "Huseyn", "skills" : ["Python","Django","NodeJs"], "adress" : "Baku", "age" : 19, "grade" : 76},
#     {"name" : "Cavid", "skills" : ["Java","Django","NodeJs"], "adress" : "Ganja", "age" : 38, "grade" : 99},
# ]
#
# kechen_telebeler1 = []
# kechmeyen_teleber2  = []
#
# for telebe in telebeler1:
#
#     if "Python" in telebe["skills"] and "Baku" in telebe["adress"] and telebe["age"] > 20:
#         kechen_telebeler1.append(telebe)
#     else:
#         kechmeyen_teleber2.append(telebe)
#
#
# print(kechen_telebeler1)
# print("=" * 50)
# print(kechmeyen_teleber2)
#
# proqramlashdirma_dili = input("Dili daxil edin : ")
# yashayishunvani = input("Yashayish yerinizi daxil edin : ")
# yashiniz = int(input("Yashinizi daxil edin : "))
#
# def cv_filtr_etme(dil,yashayish,yash):
#     kechen_filt = []
#     kechmeyen_filt = []
#
#     for filtr in telebeler1:
#
#         if dil in filtr["skills"] and yashayish in filtr["adress"] and filtr["age"] > yash:
#             kechen_filt.append(filtr["name"])
#         else:
#             kechmeyen_filt.append(filtr["name"])
#
#     return "Kechenler " , kechen_filt ,"\n", "kechmeyen " , kechmeyen_filt
#
#
# print(cv_filtr_etme(proqramlashdirma_dili,yashayishunvani,yashiniz))
#
#
#
# employees = {
#     101 : ("Murad","IT",1200),
#     102 : ("Nurlan","QA",1500),
#     103 : ("Kenan","DevOps",1700),
#     104 : ("Camal","HR",1200)
# }
#
# for id , (name , department, salary) in employees.items():
#     if salary > 1200 :
# #         print(f"{name} ")
#
# avtomobiller = {
#
#     "BMW" : (1999,56400),
#     "KIA" : (2020,37000),
#     "HYND" : (2000,25000),
# }
#
# for avto , info  in avtomobiller.items():
#     il , qiymet = info
#     print(f"{avto} - Ili {il}, qiymet {qiymet}")



telebeler1 = [
    {"name" : "Murad", "skills" : ["Java","Python","Django"], "adress" : "Baku", "age" : 27, "grade" : 66},
    {"name" : "Kenan", "skills" : ["Python","NodeJs"], "adress" : "Baku", "age" : 20, "grade" : 55},
    {"name" : "Nurlan", "skills" : ["Java","Python","NodeJs"], "adress" : "Sumgait", "age" : 19, "grade" : 82},
    {"name" : "Huseyn", "skills" : ["Python","Django","NodeJs"], "adress" : "Baku", "age" : 19, "grade" : 76},
    {"name" : "Cavid", "skills" : ["Java","Django","NodeJs"], "adress" : "Ganja", "age" : 38, "grade" : 99},
]

kechen_telebeler1 = []

for telebe in telebeler1:

    if "Python" in telebe["skills"]:
        kechen_telebeler1.append(telebe["name"])

for i in kechen_telebeler1:
    print(i)

total_cost_review = 200
cv_request_energy = 60

for a in telebeler1:
    if total_cost_review < cv_request_energy:
        print("Cv yoxlamasi uchun balans yoxdur")
        break


    total_cost_review -= cv_request_energy
    print(f"{a['name']} cv-sine baxilir ")







