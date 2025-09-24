s = input()
print(len(s)) #Tra ve do dai chuoi s

print(s.lower()) #In ra xau da chuyen thanh full chu thuong
#Bonus: s.islower() la ham kiem tra chu thuong trong xau, tra ve True/ False

print(s.upper()) #In ra xau da chuyen thanh full chu hoa
#Bonus: s.isupper() la ham kiem tra chu hoa trong xau, tra ve True/ False

print(s.lower().capitalize()) #Chuyen chu cai dau cua xau thanh chu hoa, con lai chuyen thanh chu thuong
#Lenh print(s.upper().capitalize()) cung ra ket qua y nhu vay!

print(s.title()) #Chuyen toan bo chu cai dau cua moi tu (sau dau cach) thanh chu hoa, con lai chu thuong

print(s.swapcase()) #Chuyen chu thuong thanh hoa, hoa thanh thuong

print(s.isalnum()) #Kiem tra chuoi s xem co chi chua ca 2 loai ki tu SO va CHU khong, tra ve True/ False

print(s.isalpha()) #Kiem tra chuoi s xem co chi chua cac ki tu CHU khong, tra ve True/ False

print(s.isdigit()) #Kiem tra chuoi s xem co chi chua cac ki tu SO khong, tra ve True/ False
#Tuong tu, ta co s.isnumeric() cung la kiem tra so nhu lenh s.isdigit()

#Bonus: Dau cach " " vua khong phai so, vua khong phai chu. Neu s co dau " " --> False

print(s.split(" ")) #Cat chuoi s thanh cac chuoi con bang cach dung 'f'. VD: 'VietfNam''-->'Viet' 'Nam'
#Bonus: s.split() neu ko dien gi vao () thi ham se xoa cac khoang trang thua va chi cat thanh cac tu trong xau

print(" ".join(s.split())) #Noi cac phan tu cua s (sau khi da tach bang split) bang dau " "

print(s.replace("Sa", "Dao")) #Thay the chu Sa trong xau s thanh chu Dao
#Luu y: replace(v,n) chi thay v thuong thanh n, khong thay V hoa thanh n

print(s[0:5]) #Lay cac ki tu tu s[0] den s[4] va in ra
"""
Luu y: co the dung so am cho chuoi. VD: s[-1] la phan tu cuoi cung cua s, s[-2] la phan tu dung truoc s[-1]
---> Truy cap tu cuoi len dau
"""

ans = s.split()[::-1]
print(" ".join(ans)) #Dao nguoc vi tri cac tu trong xau s, tra ve xau ans
