name=str(input("Enter your name: "))
maths=int(input("Enter your marks in Maths: "))
eng=int(input("Enter your marks in English: "))
sci=int(input("Enter your marks in Science: "))
hindi=int(input("Enter your marks in Hindi: "))
sst=int(input("Enter your marks in Social Science: "))
total=maths+eng+sci+hindi+sst
per=(total/500)*100
print(name,'Got',per,'%')
