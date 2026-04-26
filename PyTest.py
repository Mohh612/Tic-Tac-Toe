import pygame
import sys
git init
pygame.init()
screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("test")
font = pygame.font.Font(None, 250)
clock = pygame.time.Clock()
screen.fill((255, 255, 255))
pygame.draw.rect(screen, (0, 0, 0), [0, 0, 600, 600], 10)
pygame.draw.rect(screen, (0, 0, 0), [200, 0, 200, 600], 10)
pygame.draw.rect(screen, (0, 0, 0), [0, 200, 600, 200], 10)
turn = "X"
board = [
     ["","",""]
    ,["","",""]
    ,["","",""]
]
z = False
turns = 0
while z == False:
    b = 9
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            coordinates = []
            for num in range(len(pos)):
                if 0 <= pos[num] <= 200:
                    coordinates.append(1)
                elif 200 <= pos[num] <= 400:
                    coordinates.append(2)
                elif 400 <= pos[num] <= 600:
                     coordinates.append(3)
            if board[coordinates[0]-1][coordinates[1]-1] == "":
                if turn == "X":
                    letter = font.render(turn, True, (255, 100, 100))
                    screen.blit(letter, (coordinates[0] * 200 - 155
                    , coordinates[1] * 200 - 170))
                    board[coordinates[0]-1][coordinates[1]-1] = turn
                    turn = "O"
                    turns += 1
                    print(turns)
                elif turn == "O":
                    letter = font.render(turn, True, (100, 100, 255))
                    screen.blit(letter, (coordinates[0] * 200 - 170
                    , coordinates[1] * 200 - 170))
                    board[coordinates[0]-1][coordinates[1]-1] = turn
                    turn = "X"
                    turns += 1
                    print(turns)
    if turns >= 5:
        for i in range(3):
            if board[0][i] == board[1][i] == board[2][i] and board[0][i] != "":
                z = True
                print("winner is ", board[0][i])
                break
            elif board[i][0] == board[i][1] == board[i][2] and board[0][i] != "":
                z = True
                print("winner is ", board[i][0])
                break
            elif board[0][0] == board[1][1] == board[2][2] and board[0][0] != "":
                z = True
                print("winner is ", board[0][0])
                break
            elif board[0][2] == board[1][1] == board[2][0] and board[0][2] != "":
                z = True
                print("winner is ", board[0][2])
                break
    for i in range(len(board)):
        for v in range(len(board[i])):
            if board[i][v] != "":
                b -= 1
    if b == 0:
        z = True
        print("draw")
    pygame.display.flip()
    clock.tick(60)
    input("Press Enter to exit...")