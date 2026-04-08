# 1
string = input("Ismingizni kiritng: ")

if len(string) <= 2:
    print(string)
else:
    print(string[0] + "x" * len(string[1:-1]) + string[-1])

# 2
x = ("a", "b", "c", "d")
print(x)

res = tuple(enumerate(x))
print(res)

# 3
def reverse_strings(tpl):
    return tuple(s[::-1] for s in tpl)

data = ("apple", "banana", "ok")
result = reverse_strings(data)

print(result)

# 4
data = {"a": "1", "b": "2"}

new_data = {value: key for key, value in data.items()}

print(new_data)

# 5
b = {"it": "vov", "mushuk": "miyov", "sigir": "muu"}

a = input("Hayvon nomini kiriting: ")

if a in b:
    print(b[a])
else:
    print("Bunday hayvon  yo‘q")

# 6
a = int(input("Ball kirit: "))

def ball(b):
    if 100 >= b >= 90:
        print("A")
    elif 89 >= b >= 70:
        print("B")
    elif 69 >= b >= 50:
        print("C")
    else:
        print("D")

ball(a)

# 7
a = input("Ism kirit: ")
print(a)


def uzunli(b):
    if b in a :
        if len(a) <= 3:
            print("qisqa")
        elif  5 >= len(a) > 3 :
            print("normal")
        elif len(a) >= 6:
            print("uzun")

uzunli(a)

# 8
d = input("soz kirit: ")
x = input("soz kirit: ")

a = (lambda b,c: (b + c)[::-1])(d,x)
print(a)

# 9
i = int(input("Son kirit: "))
a = lambda b: b * 60
print(a(i))

# 10
a = int(input("Yosh kirit: "))

b = lambda c:"Ruxsat" if c >= 18 else "Taqiqlanadi"
print(b(a))

# 11
roy = [3, 126, 4.21, 701, 99.9, 1001, 100, 7]
print(roy)

a = list(filter(lambda c: 999 >=  c >= 100, roy))
print(a)
