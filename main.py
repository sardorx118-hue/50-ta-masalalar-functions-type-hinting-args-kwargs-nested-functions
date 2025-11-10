# def uchta(son1:int,son2:int,son3:int):
#     return son1+son2+son3
# print(uchta(10,15,20))
# 2.
# def matn(matn1:str):
#     return matn1.upper()
# print(matn("Sardor"))
# 3.
# def irish(*son4):
#     return irish
# kvadrat=lambda x: x**2
# print(kvadrat(5))
# 4.
# def ismlar(*ism):
#     return f"Salom {ism}"
# print(ismlar("Sardor"))
# 5.
# def ortachalar(son1:int,son2:int)->float:
#     ortachaqiymat=(son1+son2)/2
#     return ortachaqiymat
# print(ortachalar(10,100))
# 6.
# def engkatta(list1:list)->int:
#     katta=list1[0]
#     for sodr in list1:
#         if katta<=sodr:
#             katta=sodr
#     return katta
# print(engkatta([1,2,3,4,5,6,7,8,9,10,100]))
# 7.
# def string(*args:str):
#     return len(*args)
# print(string("Hello World!"))
# 8.
# def argument(*args)->float:
#     res=1
#     for i in args:
#         res=res*i
#     return res
# print(argument(12,20,12))
# 9.
# def nimadir(**kwargs):
#     for i in kwargs.keys():
#         print(kwargs[i],end=" ")

# nimadir(ism="Sardor",familya="Xaydarov",yosh=13)
# 10.
# def juft_sonlar(*my):
#     for i in my:
#         if i%2==0:
#             print(i)
#     return juft_sonlar
# juft_sonlar(12,1,14,13,15,16,30,37,39)
# 11.
# def minNum(son1:int, son2:int, son3:int):
#     print(min(son1, son2, son3))
#     return min(son1, son2, son3)
# minNum(1, 2, 3)
# 12.
# def function(matn:str):
#     return len(matn)
# print(function("Salom dunyo"))
# 13.
# def boglash(*args):
#     return "".join(args)
# print(boglash("Qalesan","Hello","Hi","World"))
14.
# def talaba_baholar(**kwargs):
#     for i in kwargs.keys():
#         print(kwargs[i],end=" ")

# talaba_baholar(matematika=5)
# 15.
# def avarage(list1:list)->list:
#     res=sum(list1)/len(list1)
#     return res
# print(avarage([1,2,3,4,5,6,7,8,9,10]))
# 16.
# def topish(*args)->float:
#     faktorial=5
#     for i in args:
#         faktorial*=i
#     return faktorial
# print(topish(5))
# 17.
# def reverse(soz:str):
#     return (soz[::-1])
# print(reverse("Hello Sardor!"))
# 18.
# def engkatta2(*args):
#     katta2=args[0]
#     for i in args:
#         if katta2<=i:
#             katta2=i
#     return katta2
# print(engkatta2(12,100,23))
# 19.
# def hero(**kwargs):
#     print(kwargs.keys())
# hero(son=6,ism="Jasur",familya="Jektullayevich")
# 20.
# n=int(input("n-sonbi kiriting"))
# def nson(*args):
#     res=0
#     for i in range(1,n+1,1):
#         res=res+i
#     return res
# print(nson(n))
# 21.
# def juft_sonlar2(list1:list):
#     list2=[]
#     for i in list1:
#         if i%2==0:
#             list2.append(i)
#     return list2
# royxat=[12,13,14,15,16,17,18,19,20]
# print(juft_sonlar2(royxat))
22.
# def enguzun(*args):
#     uzun=args[0]
#     for i in args:
#         if uzun>=i:
#             uzun=i
#     return uzun
# print(enguzun("Hello","My"))
23.
# def mahsulot(**kwargs)->float:
#     res=0
#     for i in kwargs:
#         res+=kwargs[i]
#     print(res/len(kwargs))
# mahsulot(olma=20000,olcha=27000,sabzi=35000)
24.
# 25.
# def tashqi(soz1):
#     print(f"{soz1},Tashqi funksiya")
#     def ichki(son1:int):
#         return son1*2
#     print(ichki(5))
# tashqi("Hello")
# 26.
# def tashqi_function(soz1:str):
#     print(f"{soz1} World!")
#     def ichki_function(soz1:str):
#         return soz1.upper()
#     print(ichki_function("hello world"))
# tashqi_function("Hello")
27.
# def ortachalar2(*args)->float:
#     sum=0
#     for i in args:
#         sum=sum + i
#     return sum/len(args)
# print(ortachalar2(12,14,15))
# 28.
# def yangi(list1:list):
#     list2=[]
#     for i in list1:
#         if i>0:
#             list2.append(i)
#     return list2
# royxat=[1,2,3,4,5,6,7,-1,-2,-3]
# print(yangi(royxat))
# 29.
# def unli(matn1:str):
#     unlilar="aieou"
#     for harf in matn1:
#         if harf in unlilar: 
#             print(harf)
# unli('hello')
# 30.
# def my_function(**kwargs):
#     print(kwargs.items())
# my_function(ism = "Tobby", familya= "Kaylnoch",shahar="Amerika")
# 31.
# def prime_number(son:int)->str:
#     if son<2:
#         return f'tub son emas'
#     else:
#         for boluvchi in range(2,son,1):
#             if son%boluvchi==0:
#                 return f'tub emas'
#             else:
#                 continue
#         else:
#             return f'Tub son'
# print(prime_number(8))
# print(prime_number(16))
# print(prime_number(12))
32.
# def sorted(*args):
#     list1 = list(args)
#     list1.sort()
#     print(list1)

# sorted(1, -2, 3)
# 33.
# def outer(matn1):
#     def inner():
#         return matn1.split() 
#     print(inner())
# outer("hello my friend")
34.
# def talaba(**kwargs)->float:
#     res=0
#     for i in kwargs:
#         res += kwargs[i]
#     print(res/len(kwargs))

# talaba(matematika=4,fizika=5,geografiya=5)
35.
# def yagona(list1:list)->str:
#     res = ''
#     for i in list1:
#         res = res + ',' + str(i)
#     return res
# print(yagona([12,13,14,15,26]))
36.
# def takror(list1:list)->int:
#     return list1.count("hello")

# royxat=[12,12,12,13,"hello","hello","hello","hello"]
# print(takror(royxat))
37.
38.
# def outer2(son1: int)->list:
#     def inner2(son2:int)->list:
#         res=[]
#         for i in range(1,son1+1):
#             if son1%i==0:
#                 res.append(i)
#         return res
#         return inner2(son1)
# print(outer2(12))
39.
40.
# 41.
# def palindrom(*args)->list:
#     res=[]
#     for i in args:
#         if i==i[::-1]:
#             res.append(i)
#     return res
# print(palindrom("level","dunyo","radar","python","madam"))
42.
# def katta_harf(matn: str)->str:
#     return matn.capitalize()
# print(katta_harf('salom'))
43.    
# def ajratish(*args)->tuple:
#     musbat=[]  
#     manfiy=[]
#     nol=[]
#     for i in args:
#         if i>0:
#             musbat.append(i)
#         elif i<0:
#             manfiy.append(i)
#         else:
#             nol.append(i)
#             print(musbat,manfiy,nol)
#         return (musbat,manfiy,nol)
# print(ajratish(5,-3,0,7,-1,0,4,-6))
44.
45.
46.
# def chastota(matn:str)->dict:
#     res={}
#     for harf in matn:
#         if harf in res:
#             res[harf]+=1
#         else:
#             res[harf]=1
#     return res
# print(chastota("Salom o'rtoq"))
# 47.
# sozlar=["ales","erd","billion"]
# tartib=sorted(sozlar)
# print(tartib)
48.
# 49.
# def kvadrat(list1:list)->int:
#     return list1**2
# print(kvadrat(12))
50.