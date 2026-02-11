

# -- variable = [element,element1,element3]

#-- list -> index[0]
adlar_yashlar = ["Nurlan",32,"Huseyn",19,True,19.99]
#
#
# print(adlar[3])
# adlar.insert(0,"Nazim")
# print(adlar)
# print(adlar[3])
# print(adlar.pop())
# print(adlar)
#
# adlar.sort()
# print(adlar)
# print(adlar)
# adlar.remove("Ali")
# print(adlar)

reqemler = [6,10,13,19,98,67.8,88,100,1]

reqemler.append(55)

reqemler_yeni = []

for list in reqemler:
    if list > 55:
        reqemler_yeni.append(list)

print(reqemler_yeni)

#
# adlar = ["Murad","Ali","Camal","Kamal","Emil","Elnur"]
#
# yeni_adlar = []
#
#
# for ad in adlar:
#     if "a".casefold() in ad.casefold():
#         yeni_adlar.append(ad)
#
# print(yeni_adlar)

# -- dictionary_variable = {key : value}
#
# telebe = {
#     "name" : "Murad",
#     "age" : 19,
#     "avtomobil" : True,
#     "ixtisas" : "Developer",
#     "weight" : 150.88,
#     "height" : 1.86
# }
#
# print(telebe.get("name"))
# print(telebe.get("avtomobil"))
# print(telebe["weight"])

#
# for i in telebe.values():
#     print(i)
#
# for key , value in telebe.items():
#     print(f"{key}: {value}",end=" ")
#
# for i in telebe.items():
#     if telebe["age"] > 18:
#         print("Telebe 18 yashdan yuxaridir")
#         break
#



# telebe = {
#     "name" : "Murad",
#     "ixtisas" : ["IT","Data Science","AI Engineer"]
# }
#
# yeni_list = []
# #
#
# for i in telebe.items():
#     if "IT" in i[1] :
#         yeni_list.append(i)
# print(yeni_list)

list = [
    {"name" : "Nazim" , "age" : 16},
    {"name" : "Murad" , "age" : 30},
    {"name" : "Camal" , "age" : 19},
    {"name" : "Kenan" , "age" : 18}
]

# for l in list:
#     print (l)
#

# ad_axtar = input("Xahish edirik axtardiginiz adi daxil edin ")
#
# yeni_list = []
# for l in list:
#     if l["name"] == ad_axtar:
#         yeni_list.append(l)
#     else:
#         print("Bele bir data yoxdur ")
#
# print(yeni_list)
#
#
# user = {"username" : "admin" , "password" : "12345"}
#
# logged = False
#
# while not logged:
#     userinput = input("Shifreni daxil edin")
#     if userinput == user["username"]:
#         logged = True
#         print("Shifreni tapdiniz")
#     else:
#         print("Shifre duzgun deyil")
#
# print(userinput)
# #
#
#
# telebe = { # Nurlan - K , V{age-K,adress-v}
#     "Nurlan" : {"age" : 18 , "address" : "Baku"},
#     "Murad" : {"age" : 30 , "address" : "Sumgait"},
#     "Camal" : {"age" : 20 , "address" : "Culfa"},
#     "Kenan" : {"age" : 19 , "address" : "Lenkeran"}
# }
#
# #
# # for ad , info in telebe.items():
# #     print(f"{ad} ")
# #     for yash , info2 in info.items():
# #         print(f"{yash},{info2}")
# #     print("________")
# #
# #
# # for lis in telebe.values():
# #     print(f"{lis} ")
#
# responses = {
#     "u1" : {"username" : "admin", "status" : "success"} ,
#     "u2" : {"username" : "user", "status" : "failed"} ,
#     "u3" : {"username" : "user", "status" : "waited"} ,
#     "u4" : {"username" : "admin", "status" : "pending"} ,
#     "u5" : {"username" : "moderator", "status" : "error"} ,
#     "u6" : {"username" : "user", "status" : "success"}
# }
#
# success = {}
# failed = {}
#
# for uid , info in responses.items():
#     if info["status"] == "success":
#         success[uid] = info
#         print("kechenler Elave edildi")
#     else:
#         failed[uid] = info
#         print("Kechmeyenler elave edildi")
#
# print(success,"Kechenler")
# print(failed,"Kechmeyenler")
#
#
#


#,kajhsxzhjxbcjzabxczxc

""" 
,mznbxc,mnzxc"""

