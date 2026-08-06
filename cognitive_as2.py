import random
from collections import Counter

roll_no=1024170396

# 1

digits=[int(x) for x in str(roll_no)]
L=[x*10 for x in digits]

# 1(i)

print(L)

# 1(ii)

L.append(50)
print(L)

L.insert(3,80)
print(L)

# 1(iii)

L.remove(50)
print(L)

L.pop()
print(L)

# 1(iv)

L.sort()
print(L)

L.sort(reverse=True)
print(L)

# 1(v)

print(L[:3])
print(L[-3:])

# 1(vi)

avg=sum(L)/len(L)
new_list=[x for x in L if x>avg]
print(new_list)

# 2

scores=tuple(L[:8])

# 2(i)

print(max(scores))
print(scores.index(max(scores)))
print(min(scores))
print(scores.count(min(scores)))

# 2(ii)

print(list(scores[::-1]))

# 2(iii)

x=int(input("Enter score: "))
if x in scores:
    print(scores.index(x))
else:
    print("Not present")

# 2(iv)

try:
    scores[0]=100
except Exception as e:
    print(e)

# 2(v)

first,second,*remaining=scores
print(first)
print(second)
print(remaining)

# 3

random.seed(roll_no)

# 3(i)

numbers=[random.randint(100,900) for _ in range(100)]
print(numbers)

# 3(ii)

odd=[x for x in numbers if x%2]
print(len(odd))
print(odd)

# 3(iii)

even=[x for x in numbers if x%2==0]
print(len(even))
print(even)

# 3(iv)

def isPrime(n):
    if n<2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True

primes=[x for x in numbers if isPrime(x)]
print(len(primes))
print(primes)

# 3(v)

cnt=Counter(numbers)
num,freq=cnt.most_common(1)[0]
print(num)
print(freq)

# 4

d=digits[:8]
A={x*7 for x in d}
B={x*9 for x in d}

print(A)
print(B)

# 4(vi)

print(A.union(B))

# 4(vii)

print(A.intersection(B))

# 4(viii)

print(A.difference(B))
print(B.difference(A))

# 4(ix)

print(A.symmetric_difference(B))

# 4(x)

print(A.issubset(B))
print(B.issuperset(A))

# 4(xi)

x=int(input("Enter value: "))
A.discard(x)
print(A)

# 5

my_dict={
    "name":"Harkamal Singh",
    "roll_no":"1024170396",
    "branch":"Computer Science and Engineering",
    "age":20,
    "city":"Patiala"
}

# 5(i)

my_dict["location"]=my_dict.pop("city")
print(my_dict)

# 5(ii)

my_dict["cgpa"]=9.84
print(my_dict)

# 5(iii)

my_dict["age"]+=1
print(my_dict)

# 5(iv)

d1=my_dict.copy()
print(d1.pop("branch"))
print(d1)

d2=my_dict.copy()
del d2["branch"]
print(d2)

# 5(v)

for k,v in my_dict.items():
    print(k,"->",v)

# 5(vi)

if "email" in my_dict:
    print(my_dict["email"])
else:
    print("Email not found")

# 5(vii)

friend_dict={
    "name":"Paras Sharma",
    "roll_no":"1024170395",
    "branch":"Computer Science and Engineering",
    "age":20,
    "city":"Chandigarh"
}

merged={**my_dict,**friend_dict}
print(merged)

# 5(viii)

string_dict={k:v for k,v in my_dict.items() if isinstance(v,str)}
print(string_dict)