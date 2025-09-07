message= "hello world"
print(message[6:11])
print(message[0:5])
print(message[1:4])
message= "hello world"
print(message[6:10])
#print(message.uppercase())
#print(message.lowercase()) those 2 gave us an error bcos of the misspelling.
print(message.upper())
print(message.lower())
#print(message.count())
   # very close becos this is the bracket but would still show error becos there is nothing in the bracket
#print(message.count{}) 
#print(message.count[]) error becos "count" should have something in the bracket
print(message.count("world"))
print(message.count("hello"))
print(message.count("hello world"))
print(message.count("""hello 
                    world"""))#why is the result 0? ok i see, there is nothing like that in our variable.
#print(message.count(o)) error no quotation mark
print(message.count("o")) # "o" appears 2 times in our value
print(message.find("world")) #because w is no.6
print(message.find("pot")) # -1 is the result of any word
                            #not found in the value.

mess= "hi"
name= "caleb"
printing = mess + " " + name 
print(printing)

nam = "peter"
plane = "basket"
print(f"'{nam}' loves '{plane}'") # result: 'peter' loves
                                  # 'basket'
print(f"{nam} loves {plane}") # result; peter loves basket
                 #OR
place_holder = f"{nam} loves {plane}"
print(place_holder)              
pat = "hey world"
#print(pat.len(5)) error becos of the position of the "len"
print(len(pat))
#type is a function that shows the class of a code e.g;
#pit = 2: print(type(pit)) run & result: class 'int'
# note: "/" divides normally, "//" gives the whole number of what was divided and "%" gives the remainder

num =1
num = num + 1
print(num)
#abs(absolute value) eliminates the negative sign of a num
print(abs(-13)) # result is 13
print(abs(4)) # result is 4
#round a type of built-in function that rounds a decimal to the nearest whole num.
print(round(4.85))
print(round(3.06, 1))
__name__ = "peter"
print(__name__)


num_1= 5
num_2= 8
print(num_1 + num_2) # this added both no.s to be 13

num_1= '5'
num_2= '8'
print(num_1 + num_2) #the result is 58 not 13 becos of the string


#num_1= 5
#num_2=8
#pick_1 = str(num_1)
#pick_2 = str(num_2)
#print(pick_1 + pick_2) note: no such thing as 'str()'

#note: in a list, to get the last item in the list
#print(...[-1]) bcos -1 serves as d index there, it would always give u the last item. but when u put an index that doesnt exist, the result would always be error.
               #BUT
#it's not the same as valuable-value. when u put an index that doesnt exist, the result would be -1.

#.append(...) adds any value to make it the last item on a list. also without removing the bracket.
#.insert(...) can add any value to any position in a list and can also add another list to a list having any position and without removing the bracket. It take 2 arguments;e.g: .insert(0, "...")

#while .extend(...), take only 1 index and the new item is always after the existing list, even if u are adding a new list, the bracket wont b there.

#.pop() always remove the last item on a list.
#Popped= ... .pop() return the item that was removed.

num= [1, 2, 3, 0]
num.sort()
print(num)
num.reverse()       #to get decending order of the list
    #OR   
print(num)
num.sort(reverse=True)
print(num)            #to get decending order of the list
print(1 in num) # this 'in' shows true or false statement.

#part = [0, 1, 0.5, 15, 2, 20]
#test= part% 2
#if test==0:
 #  for p in test:
  #    print(p)


piter= {18, 1, 3}
pitr = {1, 15 , 0}
print (piter in pitr)
print(pitr.intersection(piter))
print(pitr.difference(piter))
print(pitr.union(piter))


numbs= [0, 2, 4, 0.5, 15]
def pitch_sum(numbs):
    return sum(num for num in numbs if num % 2 == 0)
    print(pitch_sum(numbs))


numbs= [0, 2, 4, 0.5, 15]
def pitch_sum(numbs):
    return sum(num for num in numbs if num % 2 == 0)
print(pitch_sum(numbs))

#numbs= [0, 2, 4, 0.5, 15]
#def pitch_sum(numbs):
 #   return sum(num for num in numbs if num % 2 == 0)
  #  print(pitch_sum(numbs))
#pitch_sum()

numbs= [0, 2, 4, 0.5, 15]
def pitch_sum(numbs):
    return sum(num for num in numbs if num % 2 == 0)
print(pitch_sum(numbs))
pitch_sum(numbs)


numbs= [0, 2, 4, 0.5, 15]
def t_sum(numbs):
    return sum(num for num in numbs if num % 2 == 0)
print(t_sum(numbs))

stud= {"name": "peter", "subjs": ["Art", "sci"]}
#print(stud["subj", 1]) error, bcos of the 1.
#print(stud["subj"(1)])  ,     ,     , ,
#print(stud["subj", (1)]) ,     ,        ,

#print(stud["subjs"][0])

#print(stud["subjs"][3]) gives error because d list does not have 3 elements

#print(stud["subjs"], stud.get(3)) #just like the above, that '.get' helps d result to show none instead of error when the list does not have d element; or key is not there 

#print(stud["subjs"].get[3])
#print(stud["subjs"].get([3]))
#print(stud["subjs"].get(3))
#print(f 'stud{"subjs"}. get(3)')

#print(f'stud{"subjs"}.get(3)') #d result is not what i wanted

#print(stud["subjs"], stud.get(3)) #d result is not what i was looking for though. 
#print(stud["subjs"][-1])

#del stud["name"]
#print(stud)

#py= stud.__reversed__()
#print(stud)
#py= stud.__reversed__()
#print(py)
#for value in stud:
 #   print(value) # this code is wrong, bcos its not giving me the values but instead the keys.
print(stud.items())
for value, key in stud.items():
    print(value, key) # but why did the result show key first?

print(stud.items())
pit ='{}, {}'.format(value, key)
for value, key in stud.items():
    print(pit)

print(stud.items())
for key, value in stud.items():
    print(key, value)


#code= [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
#def spin(code):
 #   return sum(num for num in code if [0, 1])
#print(spin(code))

#"pop" removes an item in a list, dictionaryand tuple and leter prints out the value.

code= [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
def spin(code):
    return sum(num for num in code if [0, 1])
#spy = sum.sort(num for num in code if [0, 1])

print(spin)

#ASSIGNMENTS :
#Replace all occurrences of the first character in a string with '$', except the first character itself.Replace all occurrences of the first character in a string with '$', except the first character itself.

#spill = "peter"
#ball = len(spill)
#print(ball)

#spill = "peter"
#spil = spill.replace(spill, "$")
#for l in spill.replace(spill, $):
 #   print(l)
    # spil = spill.replace(spill, "$")
    #print(spil) error
#pat = "peter"    
#def pit(pat):
  #  sky= pat[0]
 #   return sky + sky[1:].replace(pit, '$')
#print(pit("restart"))

spill = "peter"
spil = spill.replace(spill, "$")
for l in spill:
    if spill == "p":
        print("p")
        continue
    if spil == spill.replace(spill, "$"):
        print(l, spil) #this code didnt give the right ans.

user = "Admin"
logged_in = False

if user == True or logged_in:
    print("Admin page")
else:
    print("Bad creds")

if not user:
    print("salut")
else:
    print("Hi") 
 