#10

# class Oquvchi:
#     def __init__(self,ism ,familiya ,yosh):
#         self.ism=ism
#         self.familiya=familiya
#         self.yosh=yosh
#     def malumot(self):
#         return f"{self.ism} {self.familiya} ,{self.yosh}-oquvchining yoshi"
    
# class Sinf:
#     def __init__(self ,sinf):
#         self.sinf=sinf
#         self.royhat=[]
#     def oquvchi_qosh(self ,ism ,familiya ,yosh):
#         talaba=Oquvchi(ism ,familiya ,yosh)
#         self.royhat.append(talaba)
#     def final(self):
#         student="\n".join([bola.malumot() for bola in self.royhat])
#         return f"{student} va oquvchi {self.sinf} sinfga boradi"
# talaba1=Sinf(1)
# talaba1.oquvchi_qosh("Abdumajid" ,"Xudayberganov" ,14)
# talaba1.oquvchi_qosh("Ixlos" ,"Muxtor" ,14)

# print(talaba1.final())
    
#11
# class Shaxs:
#     def __init__(self ,ism ,familiya):
#         self.ism=ism
#         self.familiya=familiya
#     def malumot(self):
#         return f"{self.ism} {self.familiya}-ism shrifli odam"
# class Tanish:
#     def __init__(self ,addres):
#         self.adres=addres
#         self.royhat=[]
#     def add_person(self ,ism ,familiya):
#         odam=Shaxs(ism ,familiya)
#         self.royhat.append(odam)
#     def yakun(self):
#         kishi="".join([i.malumot() for i in self.royhat])
#         return f"{self.adres}-adresda yashovchi {kishi}"
# shaxs1=Tanish("Quruvchilar ko'chasi saxovat maxallasi")
# shaxs1.add_person("Abduvaid" ,"Xusinov")
# print(shaxs1.yakun())

#12
# class Bola:
#     def __init__(self ,sharif):
#         self.sharif=sharif
#     def malumot(self):
#         return f"{self.sharif}-oquvchining ismi {self.yosh}-yoshda"

# class Sinf:
#     def __init__(self ,sinf ,yosh):
#         self.sinf=sinf
#         self.yosh=yosh
#         self.royhat=[]
#     def oquvchi_qosh(self ,sharif):
#         student=Bola(sharif)
#         self.royhat.append(student)
#         if self.yosh==14:
#             return f"{self,sharif}-oquvchi {self.sinf}-ga boradi"
#         elif self.yosh==15:
#             return f"{self,sharif}-oquvchi {self.sinf}-ga boradi"
#         elif self.yosh==16:
#             return f"{self,sharif}-oquvchi {self.sinf}-ga boradi"
#         elif self.yosh==17:
#             return f"{self,sharif}-oquvchi {self.sinf}-ga boradi"
#         elif self.yosh==18:
#             return f"{self,sharif}-oquvchi {self.sinf}-ga boradi"
#         else:
#             return "O'quvchi maktabni bitirgan"
#     def final(self):
#         oquvchi="".join([i.malumot() for i in self.royhat])
#         return f"{oquvchi}"
# talaba1=Sinf(8 ,14)
# talaba1.oquvchi_qosh("Abdumajid Xudayberganov")
# print(talaba1.final())

#13
# class Kitob:
#     def __init__(self ,nom ,mualif ,sahifa):
#         self.nomi=nom
#         self.mualif=mualif
#         self.sahifa=sahifa
#     def malumot(self):
#         return f"{self.nomi}-kitob nomi {self.mualif}-kitobni yozgan odam ,{self.sahifa}-kitob sahifasi"
# class Kutubxona:
#     def __init__(self ,addres):
#         self.adres=addres
#         self.royhat=[]
#     def kitob_qosh(self ,nom ,mualif ,sahifa):
#         haqida=Kitob(nom ,mualif ,sahifa)
#         self.royhat.append(haqida)
#     def final(self):
#         ktob="".join([i.malumot() for i in self.royhat])
#         return f"{self.adres}-bastalangan ,{ktob}"
# kitob1=Kutubxona("Mustaqillik kochasida Toshkent viloyatida")
# kitob1.kitob_qosh("Al-jabr" ,"Al-Xorazmiy" ,800)
# print(kitob1.final())

# class Oqituvchi:
#     def __init__(self ,ism ,yosh):
#         self.ism=ism
#         self.yosh=yosh
#     def malumot(self):
#         return f"{self.ism}  {self.yosh}-yoshda"
# class  Maktab:
#     def __init__(self ,nomi):
#         self.nomi=nomi
#         self.royhat=[]
#     def oqit_qosh(self ,ism ,yosh):
#         new=Oqituvchi(ism ,yosh)
#         self.royhat.append(new)
#     def final(self):
#         teacher="".join([i.malumot() for i in self.royhat])
#         return f"{self.nomi}-maktabga {teacher} oqituvchisi kirdi"
# teacher1=Maktab("2-son")
# teacher1.oqit_qosh("Muxtarov Ixlosbek" ,22)
# print(teacher1.final())

# 25
# class Fakultet:
#     def __init__(self ,ism ,fakultet):
#         self.ism=ism
#         self.fakultet=fakultet
#     def malumot(self):
#         return f"{self.ism}"
# class  Universited:
#     def __init__(self ,nomi ,manzil):
#         self.nomi=nomi
#         self.manzil=manzil
#         self.royhat=[]
#         self.fak=0
#     def yangi_fak(self ,ism ,fakultet):
#         new=Fakultet(ism ,fakultet)
#         self.royhat.append(new)
#         self.fak+=1
#     def chiqar(self):
#         yonalish="".join([i.malumot() for i in self.royhat])
#         return f"{self.nomi} da {self.fak}-fakultetda oqiydigan student: \n{yonalish}"
# talaba1=Universited("Urdu" ,"Xorazm viloyati Urganch shaxar")
# talaba1.yangi_fak("Muxtorov Ixlosbek" ,1)
# talaba1.yangi_fak("Muxtorov Ixlosbek" ,1)
# talaba1.yangi_fak("Muxtorov Ixlosbek" ,1)

# print(talaba1.chiqar())

# class Mijoz:
#     def __init__(self ,ism ,yosh ,kredit):
#         self.ism = ism
#         self.yosh = yosh
#         self.kredit =kredit
#     def malumot(self):
#         return f"{self.ism}-mijoz ismi {self.yosh}-mijoz yoshi va mijoz {self.kredit}-som pul qoyadi"

# class Bank:
#     def __init__(self ,nomi):
#         self.nomi=nomi
#         self.royhat=[]
#     def add_people(self ,ism ,yosh ,kredit):
#         odam=Mijoz(ism ,yosh ,kredit)
#         self.royhat.append(odam)
#     def del_odam(self ,ism ,yosh ,kredit):
#         return f"Bankdan ketgan mijozlar"

# class Kino:
#     def __init__(self ,nomi ,bosh_rol ,yil):
#         self.nomi=nomi
#         self.bosh_rol=bosh_rol
#         self.yil=yil
#     def malumot(self):
#         return f"{self.nomi}-kino nomi ,{self.bosh_rol}-kino qahramooni va kino {self.yil} yilda oynalgan"
    
# class Teatr:
#     def __init__(self ,teatr_nomi):
#         self.teatr_nomi=teatr_nomi
#         self.royhat=[]
#         self.soni=0
#     def add_spektakl(self ,nomi ,bosh_rol ,yil):
#         spektakl=Kino(nomi ,bosh_rol ,yil)
#         self.royhat.append(spektakl)
#         self.soni+=1
#     def final(self):
#         chiqar="\n".join([i.malumot() for i in self.royhat])
#         return f"{self.teatr_nomi}-teatr nomi \n{chiqar}\n"
# kino1=Teatr()

# class Bank:
#     def __init__(self ,hisob):
#         self.hisob=hisob

#     def pul_qoshish(self ,pul_qosh):
#         self.pul_qosh=pul_qosh
#         return f"sizning bank hisobingizga {pul_qosh}-pul qoshildi va {self.hisob + pul_qosh} boldi"
        
#     def pul_olish(self ,pul_ol):
#         self.pul_ol=pul_ol
#         return f"sizning hisobingizda {self.hisob}-pul olindi va {self.hisob - pul_ol} boldi"
#     def malumot(self):
#         return f"Sizning balansingizda {self.hisob}-som pul bor"
# hisob1=Bank(100)
# print(hisob1.malumot())
# print(hisob1.pul_qoshish(50))
# print(hisob1.pul_olish(100))

