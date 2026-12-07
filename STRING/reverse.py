string ="bhavna"

def reverse_string(string: str)->str:
    new = ""
    for ch in string:
       new = ch + new
    return new      

print(reverse_string(string)) 