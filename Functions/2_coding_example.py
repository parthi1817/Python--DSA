#1)Temperature Conversion
def temp(value,degree):
    if degree == 'C':
        return value*9/5 +32
    elif degree =='F':
        return (value-32)*5/9
    else:
        return None
print(temp(25,'C'))
print(temp(77,'F'))