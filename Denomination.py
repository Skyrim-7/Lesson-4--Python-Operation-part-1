amount = int(input('Enter amount for withdrawal'))

note_1 = amount//100
note_2 = (amount%100)//50
note_3 = ((amount%100)%50)//10

print ('Number of notes of 100 rupees is',note_1)
print ('Number of notes of 50 rupees is',note_2)
print ('Number of notes of 10 rupees is',note_3)