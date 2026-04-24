#مشروع لعمل كلمة سر

import random 
import string

print('Welcome to the Password Generator!\n')
total_number= int( input('Enter the total number of characters in the Password: '))

letters= int( input('Enter the number of letters in the password: '))
numbers= int( input('Enter the number of numbers in the password: '))
symbols= int( input('Enter the number of symbols in the password: '))

if (letters + numbers + symbols) != total_number:
  print('Invalid input. the sum of letters, numbers and symbols does not match the password')
else:
  password=(
    random.choices (string.ascii_letters, k= letters)+
    random.choices (string.digits, k= numbers)+
    random.choices(string.punctuation, k= symbols))

  random.shuffle(password)

  finally_password= ''.join(password)

  print(f'Generated Password:{finally_password}')

