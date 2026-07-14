import hashlib

BASE62 = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'

def generate_short_code(long_url, user_id=None):
    # Include user_id in hash so same URL gives different code per user
    input_str = long_url + (user_id or "") 
    hash = hashlib.md5(input_str.encode()).hexdigest()
    number = int(hash[:8], 16)
    result = ''
    for i in range(6):
        result += BASE62[number % 62]
        number //= 62
    return result