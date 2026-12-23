def solve_n_queens(n):
    if n < 1:
        return list()

    stack = list()
    possible_combination = list()
    output = list()
    for i in range(n):
        stack.append((0, i))

    while stack:
        valid = [[1 for i in range(n)] for i in range(n)]

        row, column = stack.pop(-1)
        if len(possible_combination) == row:
            possible_combination.append(column)
        else:
            possible_combination[row] = column
            del possible_combination[row + 1 :]
        valid[row] = [0] * n

        for row in range(len(possible_combination)):
            valid[row] = [0] * n
            if row < n - 1:
                for i in range(row + 1, n):
                    valid[i][possible_combination[row]] = 0
                for i in range(1, n):
                    if row + i < n and possible_combination[row] + i < n:
                        valid[row + i][possible_combination[row] + i] = 0
                    if row + i < n and possible_combination[row] - i >= 0:
                        valid[row + i][possible_combination[row] - i] = 0
        
        for i in range(n):
            if row < (n - 1) and valid[row + 1][i] == 1:
                stack.append((row + 1, i))

        if sum(possible_combination) == n * (n - 1) / 2 and len(possible_combination) == n:
            output.append(possible_combination.copy())

    return output

solve_n_queens(5)