#ДЗ 7.2. Модифікувати рядок
def correct_sentence(text):
   if text[-1]==".":
       str1=text[0].upper()
       str2=text[1:].lower()
       text=str1+str2
       kki=text.count(".")
       if kki>1:
           for i in range(kki-1):
               ind=text.find('.')
               text = text[:ind].title() + '.' + text[ind+1:].title()
   elif text[-1]!=".":
       str1=text[0].upper()
       str2=text[1:].lower()
       text=str1+str2+"."
       kki=text.count(".")
       if kki>1:
           for i in range(kki-1):
               ind=text.find('.')
               text = text[:ind].title() + '.' + text[ind+1:].title()
   return text

assert correct_sentence("greetings, friends") == "Greetings, friends.", 'Test1'
assert correct_sentence("hello") == "Hello.", 'Test2'
assert correct_sentence("Greetings. Friends") == "Greetings. Friends.", 'Test3'
assert correct_sentence("Greetings, friends.") == "Greetings, friends.", 'Test4'
assert correct_sentence("greetings, friends.") == "Greetings, friends.", 'Test5'
print("OK")