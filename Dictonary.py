# a={"Name":"Jayant","Age":16,"City":"gwalior"}
# print(a)

# a={"Name":"Jayant","Age":16,"City":"gwalior"}
# print(a["Name"])

# a={"Name":"Jayant","Age":16,"City":"gwalior"}
# for i in a:
#     print(i,":",a[i]) 



# a=[{"name":"Bernard Arnault & family","age":74,"country":"France","self_made":"false","worth":211000},{"name":"Elon Musk","age":51,"country":"United States","self_made":"true","worth":200100},{"name":"Jeff Bezos","age":59,"country":"United States","self_made":"true","worth":114000},{"name":"Larry Ellison","age":78,"country":"United States","self_made":"true","worth":107000},{"name":"Warren Buffett","age":92,"country":"United States","self_made":"true","worth":106000}]
# sum=0
# for i in a:
#     sum=sum + i["worth"]
#     print(sum)
 


# a = [
#     {"name": "Bernard Arnault & family", "age": 74, "country": "France", "self_made": "false", "worth": 211000},
#     {"name": "Elon Musk", "age": 51, "country": "United States", "self_made": "true", "worth": 200100},
#     {"name": "Jeff Bezos", "age": 59, "country": "United States", "self_made": "true", "worth": 114000},
#     {"name": "Larry Ellison", "age": 78, "country": "United States", "self_made": "true", "worth": 107000},
#     {"name": "Warren Buffett", "age": 92, "country": "United States", "self_made": "true", "worth": 106000}
# ]
# sum = 0
# for i in a:
#     incremented_worth = i["worth"] * 1.1
#     sum += incremented_worth
#     print(sum)

# ---------frequnecy count---------

# a=["jayant","ram","shayam","jayant","ram","suu"]
# for i in set(a):
#     print(f"{i}:{a.count(i)}")

# a=["jayant","ram","shayam","jayant","ram","suu"]
# f={}
# for i in a:
#    if i in f:
#     f[i]+=1
#    else:
#     f[i]=1
# print(f)


# a = [
#     {"name": "Larry Ellison", "age": 74, "country": "France", "self_made": "false", "worth": 211000},
#     {"name": "Elon Musk", "age": 51, "country": "United States", "self_made": "true", "worth": 200100},
#     {"name": "Vivek Bhaiya", "age": 59, "country": "United States", "self_made": "true", "worth": 211000},
#     {"name": "Larry Ellison", "age": 74, "country": "United States", "self_made": "true", "worth": 107000},
#     {"name": "Elon Musk", "age": 59, "country": "United States", "self_made": "true", "worth": 211000}
# ]
# f={}
# for i in a:
#     name=i["name"]
#     if name in f:
#         f[name]+=1
#     else:
#         f[name]=1
#     age=i["age"]
#     if age in f:
#         f[age]+=1
#     else:
#         f[age]=1
#     country=i["country"]
#     if country in f:
#         f[country]+=1
#     else:
#         f[country]=1
#     self_made=i["self_made"]
#     if self_made in f:
#         f[self_made]+=1
#     else:
#         f[self_made]=1
#     worth=i["worth"]
#     if worth in f:
#         f[worth]+=1
#     else:
#         f[worth]=1
# print(f)




# a = [
#     {"name": "Larry Ellison", "age": 74, "country": "France", "self_made": "false", "worth": 211000},
#     {"name": "Elon Musk", "age": 51, "country": "United States", "self_made": "true", "worth": 200100},
#     {"name": "Vivek Bhaiya", "age": 59, "country": "United States", "self_made": "true", "worth": 211000},
#     {"name": "Larry Ellison", "age": 74, "country": "United States", "self_made": "true", "worth": 107000},
#     {"name": "Elon Musk", "age": 59, "country": "United States", "self_made": "true", "worth": 211000}
# ]
# f={}
# for i in a:
#     for k in i.values():
#      f[k]=f.get(k,0)+1
# print(f)


# l2=["laptop","mouse","mobile"]
# i2=input("enter product name")
# if(i2 in l2):
#     print("item is available")
# else:
#     print("item is not available")                          
 

# l1=[{"item":"laptop","qty":10,"price":12000},{"item":"mouse","qty":15,"price":200},{"item":"mobile","qty":6,"price":6000}]
# while True:

#  i1=input("enter product name : ")
#  for product in l1:
#     if product["item"]==i1:
#        print("item is available")


# l1 = [
#     {"item": "laptop", "qty": 10, "price": 12000},
#     {"item": "mouse", "qty": 15, "price": 200},
#     {"item": "mobile", "qty": 6, "price": 6000}
# ]

# while True:
#     i1 = input("Enter product name: ")
    

#     for product in l1:
#         if product["item"] == i1:
#             print("Item is available")
            
#             break  

#     else:
#         print("Item is not available")


# ---------------------------squares the value-------------------------

# d = {i: i * i for i in range(5)}
# print(d)








