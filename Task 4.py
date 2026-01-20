def change_number(x):
    x = 100
def change_list(lst):
    lst[0] = 999
num = 70
print("Before:", num)
change_number(num)
print("After:", num)
my_list = [60, 70, 80]
print("Before:", my_list)
change_list(my_list)
print("After:", my_list)

#in changing a number it is an integer value which does not change after
# but in list the value changes after according to the position given