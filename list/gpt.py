def mat_inp():
    print("Enter the number of rows and columns:")
    r = input("Row: ")
    c = input("Columns: ")
    mat = []
    try:
        r, c = int(r), int(c)
        for i in range(r):
            row = []
            for j in range(c):
                a = input(f"Enter element {i},{j}: ")
                try:
                    a = int(a)
                    row.append(a)
                except ValueError:
                    print("Invalid input, please enter an integer.")
                    return None  # Return None if invalid input
            mat.append(row)
    except ValueError:
        print("Invalid input for rows or columns.")
        return None  # Return None if invalid input

    return mat  # Return the matrix

# Example usage
matrix = mat_inp()
if matrix is not None:
    print("Matrix:")
    for row in matrix:
        for element in row:
            print(element, end="  ")
        print()

#incomplete
