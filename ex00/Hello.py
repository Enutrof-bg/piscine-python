ft_list = ["Hello", "tata!"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "tutu!"}
ft_dict = {"Hello" : "titi!"}

str1 = "World!"
str2 = "France!"
str3 = "Paris!"
str4 = "42Paris!"

ft_list[1] = str1

ft_tuple_temp = list(ft_tuple)
ft_tuple_temp[1] = str2
ft_tuple = tuple(ft_tuple_temp)

ft_set_temp = list(ft_set)
ft_set_temp[1] = str3
ft_set = set(ft_set_temp)

ft_dict.update({"Hello":str4})


print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)
