import secrets
import string

def generate_secure_password(length=16, use_upper=True, use_digits=True, use_symbols=True):

    symbols = ".@"
    
    pools = [string.ascii_lowercase]
    guaranteed = []
    
    if use_upper:
        pools.append(string.ascii_uppercase)
        guaranteed.append(secrets.choice(string.ascii_uppercase))
    if use_digits:
        pools.append(string.digits)
        guaranteed.append(secrets.choice(string.digits))
    if use_symbols:
        pools.append(symbols)
        guaranteed.append(secrets.choice(symbols))
    
    all_chars = ''.join(pools)
    remaining = length - len(guaranteed)
    if remaining < 0:
        raise ValueError("error")
    
    password_chars = guaranteed + [secrets.choice(all_chars) for _ in range(remaining)]
    
    for i in range(len(password_chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        password_chars[i], password_chars[j] = password_chars[j], password_chars[i]
    
    return ''.join(password_chars)

print(generate_secure_password(16))