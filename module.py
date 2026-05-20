import random 
import string



def generate_password(length = 8):
    letters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(letters) for x in range(length))
    return password
