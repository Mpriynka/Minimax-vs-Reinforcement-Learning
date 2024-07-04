def mandatory_jump(end :tuple[int, int]) -> tuple[int, int]:
    row, col = end
    end_piece = self.pos[row][col]
    possible = {[row - 1, col - 1], [row + 1, col + 1], [row - 1, col + 1], [row + 1, col -1]}
    for move in possible:
        r, c = move
        delete = [r, c]
        if self.pos[r][c] in opp[self.pos[row][col]]:
           if [r, c] == possible[0] and self.pos[r - 1][c - 1] == 0:
               r -= 1
               c -= 1
           elif [r, c] == possible[1] and self.pos[r + 1][c + 1] == 0:
               r += 1
               c += 1
           elif [r, c] == possible[2] and self.pos[r - 1][c + 1] == 0:
               r -= 1
               c += 1
           elif [r, c] == possible[3] and self.pos[r + 1][c - 1] == 0:
               r += 1
               c -= 1
           self.pos[r][c] = end_piece
           self.pos[delete[0]][delete[1]] = 0
    return (r, c)       
