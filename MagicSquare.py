def is_odd(n: int) -> bool:
    if n % 2 != 0:
        return True
    else:
        return False 

def is_doubly_even(n: int)-> bool:
    if n % 4 == 0:
        return True
    else:
        return False 

def is_singly_even(n: int) -> bool:
    if n % 4 == 2:
        return True
    else:
        return False

def print_square(square: list):
    
    max_len = len(str(size ** 2))
    for row in square:
        formatted_row = []
        for cell in row:
            formatted_row.append(cell.rjust(max_len, " "))
        print(" | ".join(formatted_row))
    print(f"All rows, columns and diagonals should sum {constant}.")

def siamese_method(square:list,size:int) -> list:
    # Start in the middle of the upper row with number one
    x,y = 0, size // 2
    square[x][y] = str(1)

    # Fill the rest of the square by filling the next number in a diaginal going up and right, and if its full then just the cell below.
    for i in range(2 ,size ** 2 + 1):
        if square[(x-1) % size][(y+1) % size] == "-":
            square[(x-1)  % size][(y+1)  % size] = str(i)
            x, y = (x-1)  % size, (y+1)  % size
        else:
            square[(x+1) % size][y] = str(i)
            x = (x + 1) % size

    return square

def complementary_pairs_method(square: list,size:int) -> list:
    # Fill square number by number
    square = [[str((i * size) + j + 1) for j in range(size)] for i in range(size)]

    # Rotate numbers that are not in the diagonal of each 4x4 cuadrant
    for row in range(size):
        for col in range(size):
            a = row % 4
            b = col % 4
            if a == b or a + b == 3:
                pass
            else:
                square[row][col] = str(size ** 2 + 1 - int(square[row][col]))

    return square

def strachey_method(size:int)-> list:
    # Create Cuadrants with numbers in ascending order
    a = [["-" for _ in range(size//2)] for _ in range(size//2)]
    a = siamese_method(a,size//2)
    b = [["-" for _ in range(size//2)] for _ in range(size//2)]
    b = siamese_method(b,size//2)
    for i in range(size//2):
        for j in range(size//2):
            b[i][j] = str(int(b[i][j]) + (size//2)**2)
    c = [["-" for _ in range(size//2)] for _ in range(size//2)]
    c = siamese_method(c,size//2)
    for i in range(size//2):
        for j in range(size//2):
            c[i][j] = str(int(c[i][j]) + (size//2)**2*2)
    d = [["-" for _ in range(size//2)] for _ in range(size//2)]
    d = siamese_method(d,size//2)
    for i in range(size//2):
        for j in range(size//2):
            d[i][j] = str(int(d[i][j]) + (size//2)**2*3)

    # Swap k colums of cuadrant a with d
    k = size // 4 
    for i in range(size//2):
        for j in range(k):
            tempa = a[i][j] 
            a[i][j] = d[i][j]
            d[i][j] = tempa

    # Swap last k-1 columns of cuadrant c with b
    for i in range(size//2):
        for j in range(k-1):
            tempc = c[i][len(c[i])-1 - j]
            c[i][len(c[i])-1 - j] = b[i][len(b[i])-1 - j]
            b[i][len(b[i])-1 - j] = tempc

    # Exange the middle cell of the first column in cuadrant a with the corresponding one in d
    tempa = a[size//4][0]
    a[size//4][0] = d[size//4][0]
    d[size//4][0] = tempa

    # Exange the middle cell of a with de middle cell in d
    tempa = a[size//4][size//4]
    a[size//4][size//4] = d[size//4][size//4]
    d[size//4][size//4] = tempa

    # Recreate big square
    square = []
    for i in range(size//2):
        square.append(a[i] + c[i])
    for i in range(size//2):
        square.append(d[i] + b[i])

    return square

while True:
    while True:
        try:
            size = int(input("Enter size of n x n magic square or 0 to exit, n: "))
            if size == 0:
                exit()
            elif size >= 3:
                break
            else:
                print("Only positive sizes greater than 2 can be done.")
        except ValueError:
            print("Please enter a number.")

    # Calculate magic constant wich all rows, columns and diagonals must equal to
    constant = int(size * (size ** 2 + 1) / 2)

    if is_odd(size):
        square = [["-" for _ in range(size)] for _ in range(size)]
        square = siamese_method(square,size)
        print_square(square)
        
    elif is_doubly_even(size):
        square = [["-" for _ in range(size)] for _ in range(size)]
        square = complementary_pairs_method(square,size)
        print_square(square)

    elif is_singly_even(size): 
        square = strachey_method(size)
        print_square(square)
