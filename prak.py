# res = <1> or <2> # truthy, falsey
print(bool(""))
print(bool(0))
print(bool(bool))
print(bool(None))

# truthy - bool(<>) = True
# falsey - bool(<>) = False

print("123123" or "awdaw")

f = ["qwe", "zxc", "fgh"]

"+*".join(f) == "qwe+*zxc+*fgh"
