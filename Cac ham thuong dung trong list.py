n = int(input())
lst = []
for i in range(n):
    lst.append(int(input()))
print(len(lst))  #In ra do dai xau lst
print(max(lst))  #In ra gia tri lon nhat trong xau lst
print(min(lst))  #In ra gia tri nho nhat trong xau lst
lst.insert(3, 11)  #Them vao vi tri lst[3 + 1] chu '11'
print(lst)
lst.remove(10)  #Xoa het tat ca chu '10' trong xau lst
print(lst)
lst.pop(5)  #Xoa phan tu lst[5 + 1] khoi xau lst
print(lst)
lst.sort()  #Sap xep xau lst theo thu tu tu nho den lon
print(lst)
lst.sort(reverse=True)  #Sap xep xau lst theo thu tu tu lon den nho
print(lst)
lst.reverse()  #Dao thu tu cac phan tu trong xau lst
print(lst)
lst.count(3)  #Dem so lan xuat hien phan tu 'v' trong xau lst
print(lst.count(3))
lst.index(6)  #Tra ve vi tri xuat hien dau tien cua 'n' trong xau lst
print(lst.index(6))
lst.index(9, 4, 9)  #Tra ve vi tri xuat hien cua 'n'  trong doan tu lst[4 + 1] den lst[9 - 1]
print(lst.index(9, 4, 9))
# Tối ưu cho dữ liệu lớn
my_set = {1, 2, 3, 4, 5}
print(3 in my_set)  # O(1) - siêu nhanh! Kiểm tra chuỗi có 3 không. Trả về True/False
