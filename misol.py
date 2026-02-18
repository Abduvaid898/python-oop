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

#dict bilan
# while True:
#     oy={
#         1:"yanvar",
#         2:"fevral",
#         3:"mart",
#         4:"aprel",
#         5:"may",
#         6:"iyun",
#         7:"iyul",
#         8:"avgust",
#         9:"sentabr",
#         10:"oktabr",
#         11:"noyabr",
#         12:"dekabr"
#     }

#     a=int(input("kiriting?"))
#     get_yozamz=oy.get(a ,"boshqa oy yoq")
#     print(get_yozamz)
#     davom=input("yes/no")
#     if davom=="no":
#         break


# class Talaba:
#     def __init__(self ,sinf ,maktab):
#         self.sinf=sinf
#         self.maktab=maktab
#     def malumot(self):
#         return f"{self.maktab}-maktabida {self.sinf}-da oqiydi"

# oquvchi1=Talaba("8" ,"2-son")
# print(oquvchi1.malumot())

# class Maktab:
#     def __init__(self ,ism ,familiya):
#         self.ism=ism
#         self.familiya=familiya
#         self.son=0
#     def oquvchi_qosh(self ,sinf):
#         self.sinf=sinf
#         self.son+=1
#         return f"{self.ism}  {self.familiya} {self.sinf}-oquvchisi ,{self.son}-oquvchi soni"
    
# oquvchi1=Maktab("Ixlos" ,"Muxtorov")
# oquvchi1.oquvchi_qosh(7)
# print(oquvchi1.oquvchi_qosh())



# class Avto:
#     def __init__(self ,model ,narx):
#         self.model=model
#         self.narx=narx
#     def rang(self):
#         return f"Moshinani rangi xar xil boladi"
#     def haqida(self):
#         return f"{self.model}-moshin modeli ,{self.narx}-moshina narxi"

# class Cobalt(Avto):
#     def rang(self ,rang):
#         return f"{self.haqida()} ,{rang} moshina rangi"
    
# avto1=Cobalt("Cobalt" ,15000)
# print(avto1.haqida())
# print(avto1.rang("qora"))
    
# from uuid import uuid4

# class Bank:
#     def __init__(self ,nomi ,id ,hisobi):
#         self.nomi=nomi
#         self.__id=id
#         self.__hisobi=hisobi
#     def get_infp(self):
#         return f"Mijozning ismi {self.nomi} ,mojoz hisobida {self.__hisobi} ,mijoz IDsi{self.__id}"
    
# mojoz1=Bank("Uzcard" ,15000000 ,uuid4())
# print(mijoz1.get_info())

#1 init-obyekt yaratilganda ishga tushadi
#2 str-print()da chiroyli korinish beradi
#3 repr-debug uchun chiroyli korinish
#4 
# 1️⃣ __init__

#  Obyekt yaratilganda ishga tushadi

# class User:
#     def __init__(self, name):
#         self.name = name

# u = User("Ali")

# 2️⃣ __str__

#  print() da chiroyli ko‘rinish beradi

# class User:
#     def __str__(self):
#         return "Bu User obyekt"

# print(User())

# 3️⃣ __repr__

#  Debug uchun rasmiy ko‘rinish

# class User:
#     def __repr__(self):
#         return "User()"

# u = User()

# 4️⃣ __len__

#  len() funksiyasini qo‘llash

# class Box:
#     def __len__(self):
#         return 5

# print(len(Box()))

# 5️⃣ __add__

#  + operatorini qo‘llash

# class A:
#     def __add__(self, other):
#         return 10 + other

# print(A() + 5)

# 6️⃣ __eq__

#  == orqali taqqoslash

# class A:
#     def __eq__(self, other):
#         return True

# print(A() == 5)

# 7️⃣ __getitem__

#  Indeks orqali olish (obj[i])

# class Data:
#     def __getitem__(self, index):
#         return index * 2

# d = Data()
# print(d[3])

# 8️⃣ __setitem__

# Indeks orqali qiymat berish

# class Data:
#     def __setitem__(self, key, value):
#         print(key, value)

# d = Data()
# d[1] = 100

# 9️⃣ __call__

#  Obyektni funksiya kabi chaqirish

# class Hello:
#     def __call__(self):
#         return "Salom"

# h = Hello()
# print(h())

# 🔟 __enter__ / __exit__

#  with bilan ishlash

# class Test:
#     def __enter__(self):
#         print("Boshlanish")
#     def __exit__(self, a, b, c):
#         print("Tugash")

# with Test():





# Dunder metodlar
# class Student:
#     def __str__(self):
#         return f"Student ismi Abduvaid"
# print(Student())

# class Avto:
#     def __repr__(self):
#         return f"Salom"
    
# avto1=Avto()
# print(avto1)

# class Son:
#     def __len__(self):
#         return 10
# print(len(Son()))

# class Qoshish:
#     def __add__(self ,a):
#         return 10+a
# print(Qoshish()+10)

# class Teng:
#     def __eq__(self, value):
#         return True
# print(Teng()==10)

# class Data:
#     def __getitem__()


# class Son:
#     def __getitem__(self ,a):
#         return a*2
    
# raqam=Son()
# print(raqam[5])


# class Son:
#     def __setitem__(self ,a ,b):
#         print(a+b)

# misol=Son()
# misol[3]=100

# class Salom:
#     def __call__(self):
#         return "Salom"
# hi=Salom() 
# print(hi())

# class Test:
#     def __enter__(self):
#         print("Boshlanish")
#     def __exit__(self, a, b, c):
#         print("Tugash")

# with Test():

# class Mijoz:
#     def __init__(self ,ism ,familiya ,yosh):
#         self.ism=ism
#         self.familiya = familiya
#         self.yosh = yosh
#     def haqida(self):
#         return f"{self.ism} {self.familiya} {self.yosh}--yosha"

# object1 = Mijoz("Abduvaid","Xusinov",15)
# print(object1.haqida())    
# qaysi_doc=int(input("Qaysi do'qtirni tanlaysiz:"))

# class Shifoxona:
#     def __init__(self ,qayer):
#         self.qayer=qayer
#         self.royhat={
#             1:"Xusinov Abduvaid" ,
#             2:"Ixlosbek Muxtorov" ,
#             3:"Xudoyberganov Abdumajid",
#             4:"Xasanboyev Go'libjon"
#         }
#         return f"{self.haqida()} {self.qayer}-da oqiydi"
    
#     def qabul(self):
#         klass = Mijoz()
#         return f"{self}uning doktori {self.royhat[qaysi_doc]} bo'ladi va u mijozga xizmat ko'rsatadi  "

# object1 = Shifoxona("xorazm")
# print(object1.qabul())

# class Mijoz:
#     def __init__(self ,ism ,familiya ,yosh):
#         self.ism=ism
#         self.familiya = familiya
#         self.yosh = yosh
#     def haqida(self):
#         return f"{self.ism} {self.familiya} {self.yosh}--yosha"

# object1 = Mijoz("Abduvaid","Xusinov",15)
# print(object1.haqida())    
# qaysi_doc=int(input("Qaysi do'qtirni tanlaysiz:"))
# class Shifoxona:
#     def __init__(self,vil):
#         self.vil = vil
#         self.royhat={
#             1:"Xusinov Abduvaid" ,
#             2:"Ixlosbek Muxtorov" ,
#             3:"Xudoyberganov Abdumajid",
#             4:"Xasanboyev Go'libjon"
#         }


# class Doktor:
#     def __init__(self ,name):
#         self.name=name
#         self.bemorlar=[]

#     def add_bemor(self ,bemor_name):
#         self.bemorlar.append(bemor_name)

#     def show_bemor(self):
#         return self.bemorlar

#     def count_bemor(self):
#         return len(self.bemorlar)
    
# class Shifoxona:
#     def __init__(self ,name):
#         self.name=name
#         self.doktorlar=[]

#     def add_doktor(self ,doc_name):
#         self.doktorlar.append(doc_name)

#     def show_doktors(self):
#         for index ,ism in enumerate(self.doktorlar):
#             print(f"{index}.{ism}")
        
# class Bemor:
#     def __init__(self ,name):
#         self.name=name
    
#     def choose_doktor(self ,doktor):
#         doktor.add_bemor(self.name)
#         print(f"{self.name} {doktor.name} ga navbatga yozildingiz")
#         print(f"Navbatda:{doktor.count_bemor()}")


# bemor1 = Bemor("Abduvaid")
# doktor1 = Doktor("Abdumajid")
# shifoxona1 = Shifoxona("tuman shifoxonasi")
# shifoxona1.add_doktor(doktor1)
# bemor1.choose_doktor(doktor1)

# class Moshina:
#     def __init__(self ,model,narx):
#         self.model=model
#         self.narx = narx
#         self.moshinalar = []
#     def boshlangich(self):
#         return f"boshlang'ich to'lov:{self.narx/2}"
       
#     def moshina_qosh(self ,tur):
#         self.moshinalar.append(tur)

#     def korish(self):
#         return self.moshinalar
    
#     def soni(self):
#         return len(self.moshinalar)
    

# class Avtosalon:
#     def __init__(self ,nomi):
#         self.nomi = nomi
#         self.brendlar = []

#     def add_brend(self ,new):
#         self.brendlar.append(new)

#     def korish(self):
#         for index ,ism in enumerate(self.brendlar):
#             print(f"{index}.{ism}")

# class Xaridor:
#     def __init__(self ,name):
#         self.name = name
#     def moshina_buy(self ,moshina):
#         moshina.moshina_qosh(self.name)
#         print(f"{self.name} {moshina.model} moshinasini oldi va {moshina.boshlangich()}")
#         print(f"Sizdan oldin:{moshina.soni()}")
        
# xaridor1=Xaridor("Humoyun")
# xaridor2 =Xaridor("ALI")
# moshina1 = Moshina("Chevrolet Qobalt" ,170000000)
# moshina2 = Moshina("Qobalt" ,419000000)
# salon1 = Avtosalon("Chevrolet SHOP")
# salon1.add_brend(moshina1)
# salon1.add_brend(moshina2)
# xaridor1.moshina_buy(moshina1)
# xaridor2.moshina_buy(moshina2)
# xaridor2.moshina_buy(moshina1)

#                           2.16.2026
# class Ovqat: 
#     def init(self, nomi, narxi): 
#         self.nomi = nomi 
#         self.narxi = narxi 
#     def get_info(self): 
#         return f"Ovqat nomi - {self.nomi}, narxi - {self.narxi}" 
# class Restoran: 
#     def init(self, r_nomi): 
#         self.r_name = r_nomi 
#         self.royhat = [] 
#     def add_ovqat(self, ovqat): 
#         self.royhat.append(ovqat) 
#     def info(self): 
#         info_pro = "\n".join([i.get_info() for i in self.royhat])
#         return f"Restoran nomi - {self.r_name}\n{info_pro}" 
# sh1 = Restoran("Sardor_kafe") 
# sh1.add_ovqat(Ovqat("Palov", 20000)) 
# sh1.add_ovqat(Ovqat("Shashlik", 15000))
# print(sh1.info())


#3
# class Ovqat:
#     def __init__(self ,ovqat,narx):
#         self.ovqat=ovqat
#         self.narx = narx
#         self.ovqatlar = [] 
#     def ovqat_qosh(self ,tur):
#         self.ovqatlar.append(tur)

#     def korish(self):
#         return self.ovqatlar
    
#     def soni(self):
#         return len(self.ovqatlar)
    

# class Restoran:
#     def __init__(self ,nomi):
#         self.nomi = nomi
#         self.turlar = []

#     def add_ovqat(self ,new):
#         self.turlar.append(new)

#     def korish(self):
#         for index ,ism in enumerate(self.turlar):
#             print(f"{index}.{ism}")

# class Xaridor:
#     def __init__(self ,name ,narx ,nechta):
#         self.name = name
#         self.narx=narx
#         self.nechta=nechta
#     def food_buy(self ,food):
#         food.ovqat_qosh(self.name)
#         print(f"{self.name} {food.ovqat} ovqatini oldi va narxi:{self.narx*self.nechta}")
#         print(f"Sizdan oldin:{food.soni()}")
# xaridor1=Xaridor("Humoyun" ,20000 ,5)
# xaridor2 =Xaridor("ALI" ,40000 ,4)
# ovqat1 = Ovqat("Polov" ,25000)
# ovqat2 = Ovqat("shashlik" ,"18000")
# res1 = Restoran("OPPA PIZA")
# res1.add_ovqat(ovqat1)
# res1.add_ovqat(ovqat2)
# xaridor1.food_buy(ovqat1)
# xaridor2.food_buy(ovqat2)


# 2.17.2026

class Yonalish:
    def __init__(self ,qayerdan ,qayerga ,narx):
        self.qayerdan=qayerdan
        self.qayerga=qayerga
        self.narx=narx
    def show_map(self):
        return f"Siz {self.qayerdan}-{self.qayerga} yo'nalishin tanladingiz"
    
    def vagon_turi(self ,tur):
        self.tur=tur
        if self.tur=="lux":
            yangi_narx=self.narx+(self.narx/2)
            return f"Sizning vagoningiz turi lux bo'lgani uchun narxiga{yangi_narx}"
        else:
            return f"Siz oddiy vagonda ketasiz"
class Poyezd:
    def __init__(self ,nomi):
        self.nomi=nomi
        self.vagon=[]
    def vagon_qosh(self ,new_vagon):
        self.vagon.append(new_vagon)
    def korish(self):
        for index ,ism in enumerate(self.vagon):
            print(f"{index}.{ism}")

class Xaridor:
    def __init__(self ,ism ,familiya ,yosh):
        self.ism=ism
        self.familiya=familiya
        self.yosh=yosh
    def chipta(self, id):
        self.id=id
        if self.yosh<=5:
            return f"{self.ism} {self.familiya} sizning yoshingiz 5dan kichik bo'lgani uchun chipta bepul"
        else:
            return f"{self.ism} {self.familiya} sizning idingzi {self.id} va siz kassadan chipta sotib oling"
    def yakuniy(self):
        print(f"{self.ism} {self.familiya} sizning yo'nalishingiz:{self.show_map()}\n{self.vagon_turi()}\n{self.chipta(123456)}")
    
xaridor1=Xaridor("Abduvaid" ,"Xusinov" ,2)
chipta1=Yonalish("Xorazm" ,"Toshkent" ,500000)
poyezd1=Poyezd("Afrosiob")
poyezd1.vagon_qosh(chipta1)
print(chipta1.show_map())
print(chipta1.vagon_turi("lux"))
print(xaridor1.chipta(123456))