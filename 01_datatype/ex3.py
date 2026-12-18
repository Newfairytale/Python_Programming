# 불리안(bool)

a = True
print(a, type(a))
print("-")
print(2 < 3)
print(2 > 3)
print(2 == 3)
print(2 != 3)
print("-")

print("apple" > "apble")
print("-")

# bool()
print(bool(3))
print(bool(0))
print(bool("hello"))
print(bool(""))
print(bool([10]))
print(bool([]))
print(bool(()))
print(bool({}))
print("-")

# None 자료형
a = None
print(a, type(a))
print(bool(a))
print("-")

if a is None:
    print("값이 없습니다.")
print("-")
