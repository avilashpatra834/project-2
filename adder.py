import itertools
def XOR(a,b):
    return int(a!=b)


def AND(a,b):
    return int(a and b)

def OR(a,b):
    return int(a or b)


def half_adder(a,b):
    s=XOR(a,b)
    c=AND(a,b)
    return s,c


def full_adder(a,b,c):
    s1,c1=half_adder(a,b)
    s2,c2=half_adder(s1,c)
    c3=OR(c1,c2)
    return s2,c2
    


def print_full_adder():
    print("_____ Half Full Truth Table _____")
    var="A | B |Cin || SUM | CARRY"
    print(var)
    print("_"*len(var))
    for i,j,k in itertools.product([0,1],repeat=3):
        s,c=full_adder(i,j,k)
        print(f'{i} | {j} | {k} || {s} | {c}')

    



def print_half_adder() :
    print("_____ Half Adder Truth Table _____")
    var="A | B || SUM | CARRY"
    print(var)
    print("_"*len(var))
    for i,j in itertools.product([0,1],repeat=2):
        s,carry=half_adder(i,j)
        print(f'{i} | {j} || {s} | {carry}')

       



if __name__== "__main__" :
    print_half_adder()
    print_full_adder()