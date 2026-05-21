dict={"sam":90,"om":100,"tabitha":85,"ace":80,"raza":83}
total=0
for i in dict.values():
    total=i+total
avg=total/5
print(avg)
print("the highest score is",max(dict.values()))
print("the lowest score is",min(dict.values()))
name=input("who's score are you looking for")
print("the score of",name,"is",dict.get(name))