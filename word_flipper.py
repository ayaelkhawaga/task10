input_sentence=input("enter sentence to reverse:\n ")
words=input_sentence.split()
reversed_words=[]

for word in words:
    my_stack=list(word)
    reversed_word= ""
    while my_stack:
        reversed_word += my_stack.pop()
    reversed_words.append(reversed_word)

output= " ".join(reversed_words)        

print("input:\n ",input_sentence)
print("reversed input:\n ",output)    
