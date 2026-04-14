import var as v

square = input("Choose where the knight starting square  (b1, g1, b8, g8): ")

x = int(square[1]) - 1
y = ord(square[0]) - ord('a')

# mark starting position as visited
v.board[x][y] = "-1"

def count_moves(x, y):
    count = 0
    for dx, dy in v.knight_moves:
        nx = x + dx
        ny = y + dy
        if 0 <= nx < 8 and 0 <= ny < 8:
            if v.board[nx][ny] != "-1":
                count += 1
    return count

move_count = 1  

for _ in range(63):
    best_move = None
    min_moves = 9 

    for dx, dy in v.knight_moves:
        nx = x + dx
        ny = y + dy

        if 0 <= nx < 8 and 0 <= ny < 8:
            if v.board[nx][ny] != "-1":
                moves = count_moves(nx, ny)

                if moves < min_moves:
                    min_moves = moves
                    best_move = (nx, ny)

    if best_move is None:
        print("Knight got stuck!")
        break

    x, y = best_move
    v.board[x][y] = "-1"
    move_count += 1

# Results
print("\nFinal Board:")
for row in v.board:
    print(row)

print("\nVisited squares:", move_count)

if move_count == 64:
    print(" Full Knight's Tour completed!")
else:
    print("  Incomplete tour.")