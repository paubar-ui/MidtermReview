d ={}
print(dir(d))
#by putting dir we get all the methods of dictionary. The most useful one is "Get"
d = {"yes": "si", "no": "no", "one": "uno", "two": "dos", "three": "tres"}
print(d)

key="yes"

if key in d:
    print(d[key])
else:
    print(f"{key} is not defined")

#if we want to get something from a dictionary, we need to first check if that key is in our dictionary.
#this is what the method "get" does for us

print(d.get(key, "Undefined"))
#this is saying, if the dictionary has our key, it will return it. If not it will return undefined.

#setdefault returns value if key found, otherwise it sets a custom value
print(d.get(key, "Undefined"))