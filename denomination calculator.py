amount=int(input("enter the value to withdraw: "))
note500= amount//500
amount %=500
note200=amount//200
amount %=200
note100=amount//100
amount%=100
note50=amount//50
amount %=50
note20=amount//20
amount %=20
note10=amount//10
print('No. of notes of ₹500: ',note500)
print('No. of notes of ₹200: ',note200)
print('No. of notes of ₹100: ',note100)
print('No. of notes of ₹50: ',note50)
print('No. of notes of ₹20: ',note20)
print('No. of notes of ₹10: ',note10)