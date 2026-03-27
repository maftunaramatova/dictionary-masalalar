# ###1-Masala:
# # Boshlang'ich dictionary: student_grades
# student_grades = {"Matematika": 90, "Fizika": 85, "Informatika": 95}
#
# # 1-vazifa: Yangi fan ("Kimyo", 88) qo‘shish
# # Kalit orqali qo‘shish: Dictionaryga yangi kalit-qiymat juftligini qo‘shish uchun kalitni to‘g‘ridan-to‘g‘ri ishlatamiz
# # Nima uchun ishlatildi: Dictionaryga yangi fan va uning bahosini qo‘shish uchun
# student_grades["Kimyo"] = 88
# result1 = student_grades
# print("1-vazifa natijasi:", result1)  # Natija: {'Matematika': 90, 'Fizika': 85, 'Informatika': 95, 'Kimyo': 88}
#
# # 2-vazifa: "Fizika" bahosini 87 ga o‘zgartirish
# # Kalit orqali o‘zgartirish: Mavjud kalitning qiymatini yangi qiymat bilan almashtirish
# # Nima uchun ishlatildi: "Fizika" fanining bahosini yangilash uchun
# student_grades["Fizika"] = 87
# result2 = student_grades
# print("2-vazifa natijasi:", result2)  # Natija: {'Matematika': 90, 'Fizika': 87, 'Informatika': 95, 'Kimyo': 88}
#
# # 3-vazifa: "Informatika" fanini o‘chirish
# # del operatori: Dictionarydan kalit-qiymat juftligini o‘chirish uchun ishlatiladi
# # Nima uchun ishlatildi: "Informatika" fanini dictionarydan olib tashlash uchun
# del student_grades["Informatika"]
# result3 = student_grades
# print("3-vazifa natijasi:", result3)  # Natija: {'Matematika': 90, 'Fizika': 87, 'Kimyo': 88}
#
# # 4-vazifa: Barcha baholar yig‘indisini topish
# # values() metodi: Dictionaryning faqat qiymatlarini ro‘yxat sifatida qaytaradi
# # sum() funksiyasi: Iterable (masalan, ro‘yxat) elementlarining yig‘indisini hisoblaydi
# # Nima uchun ishlatildi: Barcha baholarni yig‘ish uchun
# result4 = sum(student_grades.values())
# print("4-vazifa natijasi:", result4)  # Natija: 265
#
# # 5-vazifa: Baholar o‘rtachasini hisoblash
# # values() metodi: Dictionaryning qiymatlarini olish uchun
# # sum() funksiyasi: Qiymatlar yig‘indisini hisoblash uchun
# # len() funksiyasi: Dictionaryning uzunligini (elementlar sonini) qaytaradi
# # Nima uchun ishlatildi: Baholar o‘rtachasini hisoblash uchun (yig‘indi / elementlar soni)
# result5 = sum(student_grades.values()) / len(student_grades)
# print("5-vazifa natijasi:", result5)  # Natija: 88.333...
#
# # 6-vazifa: Eng yuqori bahoni topish
# # values() metodi: Dictionaryning qiymatlarini olish uchun
# # max() funksiyasi: Iterable ichidagi eng katta elementni qaytaradi
# # Nima uchun ishlatildi: Eng yuqori bahoni aniqlash uchun
# result6 = max(student_grades.values())
# print("6-vazifa natijasi:", result6)  # Natija: 90
#
# # 7-vazifa: Eng past bahoni topish
# # values() metodi: Dictionaryning qiymatlarini olish uchun
# # min() funksiyasi: Iterable ichidagi eng kichik elementni qaytaradi
# # Nima uchun ishlatildi: Eng past bahoni aniqlash uchun
# result7 = min(student_grades.values())
# print("7-vazifa natijasi:", result7)  # Natija: 87
#
# # 8-vazifa: Fanlar ro‘yxatini chop etish
# # keys() metodi: Dictionaryning faqat kalitlarini ro‘yxat sifatida qaytaradi
# # list() funksiyasi: keys() natijasini ro‘yxatga aylantirish uchun
# # Nima uchun ishlatildi: Faqat fanlar nomini ro‘yxat sifatida olish uchun
# result8 = list(student_grades.keys())
# print("8-vazifa natijasi:", result8)  # Natija: ['Matematika', 'Fizika', 'Kimyo']
#
# # 9-vazifa: Baholar ro‘yxatini chop etish
# # values() metodi: Dictionaryning faqat qiymatlarini ro‘yxat sifatida qaytaradi
# # list() funksiyasi: values() natijasini ro‘yxatga aylantirish uchun
# # Nima uchun ishlatildi: Faqat baholarni ro‘yxat sifatida olish uchun
# result9 = list(student_grades.values())
# print("9-vazifa natijasi:", result9)  # Natija: [90, 87, 88]
#
# # 10-vazifa: Dictionary bo‘sh yoki yo‘qligini tekshirish
# # len() funksiyasi: Dictionaryning uzunligini (elementlar sonini) qaytaradi
# # == 0: Uzunlik 0 ga teng bo‘lsa, dictionary bo‘sh deb hisoblanadi
# # Nima uchun ishlatildi: Dictionaryda element bor yoki yo‘qligini tekshirish uchun
# result10 = len(student_grades) == 0
# print("10-vazifa natijasi:", result10)  # Natija: False
#
#
# ##2-Masala:
# # Boshlang'ich dictionary: fruits
# fruits = {"olma": 5000, "banan": 12000, "uzum": 8000}
#
# # 1-vazifa: "anor" mevani 10000 so‘m bilan qo‘shish
# # Kalit orqali qo‘shish: Dictionaryga yangi kalit-qiymat juftligini qo‘shish
# # Nima uchun ishlatildi: Yangi meva va narxini qo‘shish uchun
# fruits["anor"] = 10000
# result1 = fruits
# print("1-vazifa natijasi:", result1)  # Natija: {'olma': 5000, 'banan': 12000, 'uzum': 8000, 'anor': 10000}
#
# # 2-vazifa: "banan" narxini 15000 ga o‘zgartirish
# # Kalit orqali o‘zgartirish: Mavjud kalitning qiymatini yangi qiymat bilan almashtirish
# # Nima uchun ishlatildi: "banan" narxini yangilash uchun
# fruits["banan"] = 15000
# result2 = fruits
# print("2-vazifa natijasi:", result2)  # Natija: {'olma': 5000, 'banan': 15000, 'uzum': 8000, 'anor': 10000}
#
# # 3-vazifa: "uzum" ni o‘chirish
# # del operatori: Dictionarydan kalit-qiymat juftligini o‘chirish uchun ishlatiladi
# # Nima uchun ishlatildi: "uzum" mevani dictionarydan olib tashlash uchun
# del fruits["uzum"]
# result3 = fruits
# print("3-vazifa natijasi:", result3)  # Natija: {'olma': 5000, 'banan': 15000, 'anor': 10000}
#
# # 4-vazifa: Narxlarning umumiy summasini topish
# # values() metodi: Dictionaryning faqat qiymatlarini ro‘yxat sifatida qaytaradi
# # sum() funksiyasi: Iterable elementlarining yig‘indisini hisoblaydi
# # Nima uchun ishlatildi: Barcha mevalar narxlarini yig‘ish uchun
# result4 = sum(fruits.values())
# print("4-vazifa natijasi:", result4)  # Natija: 30000
#
# # 5-vazifa: Eng qimmat mevani topish
# # max() funksiyasi: Iterable ichidagi eng katta elementni qaytaradi
# # key=fruits.get: max() funksiyasiga dictionary qiymatlari bo‘yicha taqqoslashni ko‘rsatadi
# # Nima uchun ishlatildi: Eng yuqori narxga ega mevani aniqlash uchun
# result5 = max(fruits, key=fruits.get)
# print("5-vazifa natijasi:", result5)  # Natija: banan
#
# # 6-vazifa: Eng arzon mevani topish
# # min() funksiyasi: Iterable ichidagi eng kichik elementni qaytaradi
# # key=fruits.get: min() funksiyasiga dictionary qiymatlari bo‘yicha taqqoslashni ko‘rsatadi
# # Nima uchun ishlatildi: Eng past narxga ega mevani aniqlash uchun
# result6 = min(fruits, key=fruits.get)
# print("6-vazifa natijasi:", result6)  # Natija: olma
#
# # 7-vazifa: Narxlar ro‘yxatini tartiblang
# # values() metodi: Dictionaryning qiymatlarini olish uchun
# # sorted() funksiyasi: Iterable elementlarini tartiblab ro‘yxat sifatida qaytaradi (o‘sish tartibida)
# # Nima uchun ishlatildi: Narxlarni kichikdan kattaga tartiblash uchun
# result7 = sorted(fruits.values())
# print("7-vazifa natijasi:", result7)  # Natija: [5000, 10000, 15000]
#
# # 8-vazifa: Dictionary uzunligini topish
# # len() funksiyasi: Dictionaryning elementlar sonini qaytaradi
# # Nima uchun ishlatildi: Dictionaryda nechta meva borligini aniqlash uchun
# result8 = len(fruits)
# print("8-vazifa natijasi:", result8)  # Natija: 3
#
# # 9-vazifa: "olma" narxini chop etish
# # get() metodi: Dictionarydan kalit bo‘yicha qiymatni olish uchun ishlatiladi
# # Nima uchun ishlatildi: "olma" ning narxini xavfsiz tarzda olish uchun
# result9 = fruits.get("olma")
# print("9-vazifa natijasi:", result9)  # Natija: 5000
#
# # 10-vazifa: Barcha mevalarni alifbo tartibida chop etish
# # keys() metodi: Dictionaryning kalitlarini ro‘yxat sifatida qaytaradi
# # sorted() funksiyasi: Kalitlarni alifbo tartibida tartiblash uchun
# # Nima uchun ishlatildi: Mevalar nomini alifbo tartibida ko‘rish uchun
# result10 = sorted(fruits.keys())
# print("10-vazifa natijasi:", result10)  # Natija: ['anor', 'banan', 'olma']


##3-Masala:
# cities = {"Toshkent": 2500000, "Samarqand": 550000, "Buxoro": 280000}
#
# cities["Andijon"] = 600000
# result1 = cities
# print("1-vazifa natijasi:", result1)
#
# cities["Toshkent"] = 2600000
# result2 = cities
# print("2-vazifa natijasi:", result2)
#
# del cities["Buxoro"]
# result3 = cities
# print("3-vazifa natijasi:", result3)
#
# result4 = sum(cities.values())
# print("4-vazifa natijasi:", result4)
#
# result5 = sum(cities.values()) / len(cities)
# print("5-vazifa natijasi:", result5)
#
# result6 = max(cities, key=cities.get)
# print("6-vazifa natijasi:", result6)
#
# result7 = min(cities, key=cities.get)
# print("7-vazifa natijasi:", result7)
#
# result8 = cities
# print("8-vazifa natijasi:", result8)
#
# result9 = sorted(cities.keys())
# print("9-vazifa natijasi:", result9)
#
# result10 = len(cities) == 0
# print("10-vazifa natijasi:", result10)

##4-Masala:
#  books = {"Alximik": "Paulo Koelyo", "Shaytanat": "Tohir Malik", "1984": "George Orwell"}
#
# books["O'tkan kunlar"]
# result1 = books["Abdulla Qodiriy"]
# print("1-vazifa natijasi:", result1)

# books["Alximik"] = "Paulo Coelho"
# result2 = books
# print("2-vazifa natijasi:", result2)
#
# del books["1984"]
# result3 = books
# print("3-vazifa natijasi:", result3)
#
# books.values()
# result5 = books
# print("4-vazifa natijasi:", result5)
#
# result6 = sorted(books.keys())
# print("5-vazifa natijasi:", result6)
#
# result7 = books.get("Shaytanat")
# print("6-vazifa natijasi:", result7)
#
# result8 = len(books)
# print("8-vazifa natijasi:", result8)
#
# if "O'tkan kunlar" in books:
#     print("O'tkan kunlar kitobi bor")
# else:
#     print("O'tkan kunlar kitobi yo'q")
#
# books.clear()
# result10 = books
# print("10-vazifa natijasi:", result10)

##5-Masala:
# currencies = {"USD": 12600, "EUR": 13500, "RUB": 140}
#
# currencies["GBP"] = 16000
# result1 = currencies
# print("1-vazifa natijasi:", result1)
#
# currencies["USD"] = 12700
# result2 = currencies
# print("2-vazifa natijasi:", result2)
#
# del currencies["RUB"]
# result3 = currencies
# print("3-vazifa natijasi:", result3)
#
# result4 = sum(currencies.values())
# print("4-vazifa natijasi:", result4)
#
# result5 = max(currencies, key=currencies.get)
# print("5-vazifa natijasi:", result5)
#
# result6 = min(currencies, key=currencies.get)
# print("6-vazifa natijasi:", result6)
#
# result7 = currencies.keys()
# print("7-vazifa natijasi:", result7)
#
# result8 = sorted(currencies.values())
# print("8-vazifa natijasi:", result8)
#
# result9 = currencies.get("EUR")
# print("9-vazifa natijasi:", result9)
#
# result10 = len(currencies) == 0
# print("10-vazifa natijasi:", result10)

## 6-Masala
# inventory = {"suv": 50, "non": 100, "shokolad": 20}
#
# inventory["cola"] = 30
# result1 = inventory
# print("1-vazifa natijasi:", result1)
#
# inventory["non"] = 80
# result2 = inventory
# print("1-vazifa natijasi:", result2)
#
# del inventory["shokolad"]
# result3 = inventory
# print("3-vazifa natijasi:", result3)
#
# result4 = sum(inventory.values())
# print("4-vazifa natijasi:", result4)
#
# result5 = sum(inventory.values()) / len(inventory)
# print("5-vazifa natijasi:", result5)
#
# result6 = max(inventory, key=inventory.get)
# print("6-vazifa natijasi:", result6)
#
# result7 = min(inventory, key=inventory.get)
# print("7-vazifa natijasi:", result7)
#
# result8 = inventory.keys()
# print("8-vazifa natijasi:", result8)
#
# result9 = inventory.get("suv")
# print("9-vazifa natijasi:", result9)
#
# result10 = len(inventory) == 0
# print("10-vazifa natijasi:", result10)

##7-Masala
# athletes = {"Ali": 150, "Vali": 120, "Sardor": 180}
#
# athletes["Nodir"] = 130
# result1 = athletes
# print("1-vazifa natijasi:", result1)
#
# athletes["vali"] = 140
# result2 = athletes
# print("2-vazifa natijasi:", result2)
#
# del athletes["Sardor"]
# result3 = athletes
# print("3-vazifa natijasi:", result3)
#
# result4 = sum(athletes.values())
# print("4-vazifa natijasi:", result4)
#
# result5 = sum(athletes.values()) / len(athletes)
# print("5-vazifa natijasi:", result5)
#
# result6 = max(athletes, key=athletes.get)
# print("6-vazifa natijasi:", result6)
#
# result7 =min(athletes, key=athletes.get)
# print("7-vazifa natijasi:", result7)
#
# result8 = athletes.keys()
# print("8-vazifa natijasi:", result8)
#
# result9 = sorted(athletes.values())
# print("9-vazifa natijasi:", result9)
#
# result10 = len(athletes) == 0
# print("10-vazifa natijasi:", result10)

##8-Masala:
# menu = {"osh": 25000, "shashlik": 30000, "somsa": 5000}
#
# menu["lag‘mon"] = 20000
# result1 = menu
# print("1-vazifa natijasi:", result1)
#
# menu["somsa"] = 6000
# result2 = menu
# print("2-vazifa natijasi:", result2)
#
# del menu["shashlik"]
# result3 = menu
# print("3-vazifa natijasi:", result3)
#
# result4 = sum(menu.values())
# print("4-vazifa natijasi:", result4)
#
# result5 = max(menu, key=menu.get)
# print("5-vazifa natijasi:", result5)
#
# result6 =min(menu, key=menu.get)
# print("6-vazifa natijasi:", result6)
#
# result7 = menu.keys()
# print("7-vazifa natijasi:", result7)
#
# result8 = sorted(menu.values())
# print("8-vazifa natijasi:", result8)
#
# result9 = menu.get("osh")
# print("9-vazifa natijasi:", result9)
#
# result10 = len(menu) == 0
# print("10-vazifa natijasi:", result10)

##9-Masala:
# faculties = {"IT": 120, "Matematika": 80, "Filologiya": 60}
#
# faculties["Fizika"] = 90
# result1 = faculties
# print("1-vazifa natijasi:", result1)
#
# faculties["IT"] = 130
# result2 = faculties
# print("2-vazifa natijasi:", result2)
#
# del faculties["Filologiya"]
# result3 = faculties
# print("3-vazifa natijasi:", result3)
#
# result4 = sum(faculties.values())
# print("4-vazifa natijasi:", result4)
#
# result5 = sum(faculties.values()) / len(faculties)
# print("5-vazifa natijasi:", result5)
#
# result6 = max(faculties, key=faculties.get)
# print("6-vazifa natijasi:", result6)
#
# result7 =min(faculties, key=faculties.get)
# print("7-vazifa natijasi:", result7)
#
# result8 = faculties.keys()
# print("8-vazifa natijasi:", result8)
#
# result9 = sorted(faculties.values())
# print("9-vazifa natijasi:", result9)
#
# result10 = len(faculties) == 0
# print("10-vazifa natijasi:", result10)

##10-Masala:
# destinations = {"Parij": 500, "Dubay": 300, "Istanbul": 200}
#
# destinations["London"] = 450
# result1 = destinations
# print("1-vazifa natijasi:", result1)
#
# destinations["Istanbul"] = 250
# result2 = destinations
# print("2-vazifa natijasi:", result2)
#
# del destinations["Dubay" ]
# result3 = destinations
# print("3-vazifa natijasi:", result3)
#
# result4 = sum(destinations.values())
# print("4-vazifa natijasi:", result4)
#
# result5 = max(destinations, key=destinations.get)
# print("5-vazifa natijasi:", result5)
#
# result6 =min(destinations, key=destinations.get)
# print("6-vazifa natijasi:", result6)
#
# result7 = destinations.keys()
# print("7-vazifa natijasi:", result7)
#
# result8 = sorted(destinations.values())
# print("8-vazifa natijasi:", result8)
#
# result9 = destinations.get("Parij")
# print("9-vazifa natijasi:", result9)
#
# result10 = len(destinations) == 0
# print("10-vazifa natijasi:", result10)

##11-Masala:
#
# phones = {"iPhone 15": 12000000, "Samsung S24": 9000000, "Xiaomi 14": 6000000}
#
# phones["Redmi Note 13"] = 4500000
# result1 = phones
# print("1-vazifa natijasi:",result1)
#
# phones["Samsung S24"] = 8500000
# result2 = phones
# print("2-vazifa natijasi:",result2)
#
# del phones["Xiaomi 14"]
# result3 = phones
# print("3-vazifa natijasi:",result3)
#
# result4 = sum(phones.values())
# print("4-vazifa natijasi:", result4)
#
# result5 = sum(phones.values()) / len(phones)
# print("5-vazifa natijasi:", result5)
#
# result6 = max(phones, key=phones.get)
# print("6-vazifa natijasi:", result6)
#
# result7 =min(phones, key=phones.get)
# print("7-vazifa natijasi:", result7)
#
# result8 = sorted(phones.keys())
# print("8-vazifa natijasi:", result8)
#
# result9 = phones.get("iPhone 15")
# print("9-vazifa natijasi:", result9)
#
# result10 = sorted(phones.values(), reverse=True)
# print("10-vazifa natijasi:", result10)

##12-Masala:
# employees = {"Anvar": 8000000, "Malika": 12000000, "Javohir": 10000000}
#
# employees["Dilnoza"] = 9000000
# result1 = employees
# print("1-vazifa natijasi:", result1)
#
# employees["Anvar"] = 8500000
# result2 = employees
# print("2-vazifa natijasi:", result2)
#
# del employees["Javohir"]
# result3 = employees
# print("3-vazifa natijasi:", result3)
#
# result4 = sum(employees.values())
# print("4-vazifa natijasi:", result4)
#
# result5 = sum(employees.values()) / len(employees)
# print("5-vazifa natijasi:", result5)
#
# result6 = max(employees, key=employees.get)
# print("6-vazifa natijasi:", result6)

# result7 =min(employees, key=employees.get)
# print("7-vazifa natijasi:", result7)

# result8 = sorted(employees.keys())
# print("8-vazifa natijasi:", result8)
#
# result9 = sum(1 for v in employees.values() if v > 10000000)
# print("9-vazifa natijasi:", result9)
#
# result10 = employees.copy()
# print("10-vazifa natijasi:", result10)

##13-Masala:
# schedule = {"Matematika": 5, "Ona tili": 4, "Tarix": 3, "Fizika": 4}
#
# schedule["Ingliz tili"] = 3
# result1 = schedule
# print("1-vazifa natijasi:", result1)
#
# schedule["Matematika"] =  6
# result2 = schedule
# print("2-vazifa natijasi:", result2)
#
# del schedule["Tarix"]
# result3 = schedule
# print("3-vazifa natijasi:", result3)
#
# result4 = sum(schedule.values())
# print("4-vazifa natijasi:", result4)
#
# result5 = sum(schedule.values()) / len(schedule)
# print("5-vazifa natijasi:", result5)
#
# result6 = max(schedule, key=schedule.get)
# print("6-vazifa natijasi:", result6)
#
# result7 =min(schedule, key=schedule.get)
# print("7-vazifa natijasi:", result7)
#
# result8 = list(schedule.keys())
# print("8-vazifa natijasi:", result8)
#
# result9 = len(schedule)
# print("9-vazifa natijasi:", result9)
#
# result10 = sorted(schedule.values())
# print("10-vazifa natijasi:", result10)

##14-Masala:
# car_sales = {"Toyota": 150000, "Chevrolet": 80000, "BMW": 45000, "Mercedes": 50000}
#
# car_sales["Tesla"] = 60000
# result1 = car_sales
# print("1-vazifa natijasi:", result1)
#
# car_sales["Chevrolet"] = 90000
# result2 = car_sales
# print("2-vazifa natijasi:", result2)
#
# del car_sales["BMW"]
# result3 = car_sales
# print("3-vazifa natijasi:", result3)
#
# result4 = sum(car_sales.values())
# print("4-vazifa natijasi:", result4)
#
#
#
# result = max(car_sales, key=car_sales.get)
# print("6-vazifa natijasi:", result6)
#
# result7 =min(car_sales, key=car_sales.get)
# print("7-vazifa natijasi:", result7)
#
# result8 = list(car_sales.keys())
# print("8-vazifa natijasi:", result8)
#
# result9 = car_sales.get("iPhone 15")
# print("9-vazifa natijasi:", result9)
#
# result10 = sorted(car_sales.values(), reverse=True)
# print("10-vazifa natijasi:", result10)

























































































































































