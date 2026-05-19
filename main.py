import pygame, sys, random, time
from pygame.locals import *

# window settings
WINDOWWIDTH = 640
WINDOWHEIGHT = 480
FPS = 60

# colors
WHITE           = (255, 255, 255)
BLACK           = (  0,   0,   0)
ORANGE          = (255, 128,   0)
SKYCOLOR        = (127, 148, 252)
GRAY            = (115, 115, 115)
RED             = (205,   9,   9)
LIGHTRED        = (255,  79,  79)
BLUE            = ( 15,  21, 195)
LIGHTBLUE       = ( 72,  78, 236)
GREEN           = (  5, 192,  36)
LIGHTGREEN      = ( 66, 242,  95)
YELLOW          = (196, 187,   6)
LIGHTYELLOW     = (247, 238,  62)
SEECOLOR        = (  0, 153, 153)
LIGHTSEECOLOR   = (  0, 255, 255)
PURPLE          = (149,   9, 171)
LIGHTPURPLE     = (213,  55, 237)
SALATCOLOR      = ( 80, 100,  39)
LIGHTSALATCOLOR = (183, 247,  54)

# game settings
BOARDWIDTH = 10
BOARDHEIGHT = 20
CELLSIZE = 20
XMARGIN = (WINDOWWIDTH - BOARDWIDTH*CELLSIZE)//2
YMARGIN = (WINDOWHEIGHT - BOARDHEIGHT*CELLSIZE)//2
BLANK = ""
MOVEDOWNFREQ = 0.1
COLORS = [RED, BLUE, GREEN, YELLOW, SEECOLOR, PURPLE, SALATCOLOR]
LIGHTCOLORS = [LIGHTRED, LIGHTBLUE, LIGHTGREEN, LIGHTYELLOW, LIGHTSEECOLOR, LIGHTPURPLE, LIGHTSALATCOLOR]
NEXT_SHAPE_POS = (XMARGIN*2, YMARGIN)
NEXT_SHAPE_WIDTH = 80
NEXT_SHAPE_HEIGHT = 80

#musics

BG_MUSIC1_PATH = "sounds/bg_music1.mp3"
BG_MUSIC2_PATH = "sounds/bg_music2.mp3"
BG_MUSIC3_PATH = "sounds/bg_music3.mp3"
BG_MUSIC_PATHS = [BG_MUSIC1_PATH, BG_MUSIC2_PATH, BG_MUSIC3_PATH]




# shapes settings
T_SHAPE = [[["", "", ""],
            [1, 1, 1],
            ["", 1, ""]],

            [["", 1, ""],
            [1, 1, ""],
            ["", 1, ""]],
            
            [["", 1, ""],
            [1, 1, 1],
            ["", "", ""]],
            
            [["", 1, ""],
            ["", 1, 1],
            ["", 1, ""]]]
L_SHAPE = [[["", 1, ""],
            ["", 1, ""],
            ["", 1, 1]],
           [["", "", ""],
            [1, 1, 1],
            [1, "", ""]],
           [[1, 1, ""],
            ["", 1, ""],
            ["", 1, ""]],
            [["", "", 1],
            [1, 1, 1],
            ["", "", ""]],]
J_SHAPE = [[["", 1, ""],
            ["", 1, ""],
            [1, 1, ""]],
           [[1, "", ""],
            [1, 1, 1],
            ["", "", ""]],
           [["", 1, 1],
            ["", 1, ""],
            ["", 1, ""]],
            [["", "", ""],
            [1, 1, 1],
            ["", "", 1]],]
S_SHAPE = [[["", "", ""],
            ["", 1, 1],
            [1, 1, ""]],
           [["", 1, ""],
            ["", 1, 1],
            ["", "", 1]],]
Z_SHAPE = [[["", "", ""],
            [1, 1, ""],
            ["", 1, 1]],
           [["", 1, ""],
            [1, 1, ""],
            [1, "", ""]],]
I_SHAPE = [[["", 1, "", ""],
            ["", 1, "", ""],
            ["", 1, "", ""],
            ["", 1, "", ""]],
           [["", "", "", ""],
            [1, 1, 1, 1],
            ["", "", "", ""],
            ["", "", "", ""]]]
O_SHAPE = [[["", "", ""],
            [1, 1, ""],
            [1, 1, ""]]]
SHAPES = {"T_SHAPE": T_SHAPE,
          "L_SHAPE": L_SHAPE,
          "J_SHAPE": J_SHAPE,
          "S_SHAPE": S_SHAPE,
          "Z_SHAPE": Z_SHAPE,
          "I_SHAPE": I_SHAPE,
          "O_SHAPE": O_SHAPE}

# directions
UP = "up"
DOWN = "down"
LEFT = "left"
RIGHT = "right"

def main():
    global DISPLAYSURF, FPSCLOCK, BACKGROUND, BASICFONT, MOVE_SOUND, TINY_EXPLOSION_SOUND, START_SOUND, PLACING_SOUND

    pygame.init()
    DISPLAYSURF = pygame.display.set_mode((WINDOWWIDTH, WINDOWHEIGHT))
    ICON = pygame.image.load("images/icon_tetris.png")
    BACKGROUND = pygame.image.load("images/background.png")
    BACKGROUND = pygame.transform.scale(BACKGROUND, (WINDOWWIDTH, WINDOWHEIGHT))
    BASICFONT = pygame.font.SysFont("Silkscreen", 30, bold=True)
    FPSCLOCK = pygame.time.Clock()
    pygame.display.set_caption("Galaxy Tetris")
    pygame.display.set_icon(ICON)

    # Sound effects
    MOVE_SOUND = pygame.mixer.Sound("sounds/rotating.mp3")
    MOVE_SOUND.set_volume(0.2)
    TINY_EXPLOSION_SOUND = pygame.mixer.Sound("sounds/tiny_explosion.mp3")
    TINY_EXPLOSION_SOUND.set_volume(0.5)
    START_SOUND = pygame.mixer.Sound("sounds/start.mp3")
    START_SOUND.set_volume(0.2)
    PLACING_SOUND = pygame.mixer.Sound("sounds/placing.mp3")
    

    
    running = True
    while running:
        run_game()
        show_game_over()



def run_game():

    # making board
    main_board = make_board()
    new_shape = get_random_new_shape()
    falling_shape = get_random_new_shape()
    lastMoveDownTime = time.time()
    lines_cleared = 0
    score = 0
    scores = {
        1: 100,
        2: 300,
        3: 500,
        4: 800
    }
    level, fall_freq = calculate_level_and_fall_freq(lines_cleared)

    # play background music
    load_music_and_play()
    START_SOUND.play()

    DISPLAYSURF.blit(BACKGROUND, (0, 0))
    draw_board(main_board)
    draw_shape(falling_shape)
    draw_next_shape(new_shape)
    draw_status(score, level)
    while True:
        check_for_quit()
        for event in pygame.event.get():
                if event.type == KEYUP:
                    if event.key == K_UP or event.key == K_w:
                        MOVE_SOUND.play()
                        rotate_shape(falling_shape, RIGHT)
                        if not is_valid_pos(falling_shape, main_board):
                            rotate_shape(falling_shape, LEFT)              

                    elif event.key == K_LEFT or event.key == K_a:
                        MOVE_SOUND.play()
                        move(falling_shape, LEFT)
                        if not is_valid_pos(falling_shape, main_board):
                            move(falling_shape, RIGHT)
                    elif event.key == K_RIGHT or event.key == K_d:
                        MOVE_SOUND.play()
                        move(falling_shape, RIGHT)
                        if not is_valid_pos(falling_shape, main_board):
                            move(falling_shape, LEFT)
                    elif event.key == K_SPACE:
                        TINY_EXPLOSION_SOUND.play()
                        move_to_end(falling_shape, main_board)
                        add_to_board(falling_shape, main_board)
                        len_of_full_row = len(get_index_of_full_row(main_board))
                        lines_cleared += len_of_full_row
                        if len_of_full_row > 0:
                            score += scores[len_of_full_row]
                        level = lines_cleared // 10 + 1
                        delete_full_row(main_board) # this function will check is there full row. If yes then it will remove row and add new one.
                        
                        falling_shape = new_shape
                        new_shape = get_random_new_shape()

                    DISPLAYSURF.blit(BACKGROUND, (0, 0))
                    draw_board(main_board)
                    draw_shape(falling_shape)
                    draw_next_shape(new_shape)
                    draw_status(score, level)


                # if the key is pressing
                if event.type == KEYDOWN:
                    if event.key == K_DOWN or event.key == K_s:
                        MOVE_SOUND.play()
                        if time.time() - lastMoveDownTime > MOVEDOWNFREQ:
                            move(falling_shape, DOWN)
                            lastMoveDownTime = time.time()

                            if not is_valid_pos(falling_shape, main_board):
                                move(falling_shape, UP)

                                add_to_board(falling_shape, main_board)
                                len_of_full_row = len(get_index_of_full_row(main_board))
                                lines_cleared += len_of_full_row
                                if len_of_full_row > 0:
                                    score += scores[len_of_full_row]
                                level = lines_cleared // 10 + 1
                                delete_full_row(main_board) # this function will check is there full row. If yes then it will remove row and add new one.
                                
                                falling_shape = new_shape
                                new_shape = get_random_new_shape()
                            
                        DISPLAYSURF.blit(BACKGROUND, (0, 0))
                        draw_board(main_board)
                        draw_shape(falling_shape)
                        draw_next_shape(new_shape)
                        draw_status(score, level)

        # Falling down
        if falling_shape:
            if time.time() - lastMoveDownTime > fall_freq:
                move(falling_shape, DOWN)
                lastMoveDownTime = time.time()
                
                if not is_valid_pos(falling_shape, main_board):
                    move(falling_shape, UP)

                    if is_above_board(falling_shape):
                        return
                    
                    add_to_board(falling_shape, main_board)
                    len_of_full_row = len(get_index_of_full_row(main_board))
                    lines_cleared += len_of_full_row
                    if len_of_full_row > 0:
                        score += scores[len_of_full_row]
                    level = lines_cleared // 10 + 1
                    delete_full_row(main_board) # this function will check is there full row. If yes then it will remove row and add new one.
                    
                    falling_shape = new_shape
                    new_shape = get_random_new_shape()
                

                DISPLAYSURF.blit(BACKGROUND, (0, 0))
                
                draw_board(main_board)
                draw_shape(falling_shape)
                draw_next_shape(new_shape)
                draw_status(score, level)
                
        
        pygame.display.update()
        FPSCLOCK.tick(FPS)

def load_music_and_play():
    try:
        pygame.mixer.music.load(BG_MUSIC_PATHS[random.randint(0, len(BG_MUSIC_PATHS)-1)])
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play()
    except Exception as e:
        print("Coundn't load a background music")
        print(e)

def calculate_level_and_fall_freq(lines_cleared): 
    # Based on the lines_cleared, return the level the player is on and
    # how many seconds pass until a falling piece falls one space.
    level = int(lines_cleared / 10) + 1
    fallFreq = 0.27 - (level * 0.02)
    return level, fallFreq


def move_to_end(shape, board):
    while True:
        move(shape, DOWN)
        if not is_valid_pos(shape, board):
            move(shape, UP)
            return


def draw_status(score, level):
    score_surf = BASICFONT.render("Score: %s" % score, True, ORANGE)
    score_rect = score_surf.get_rect()
    score_rect.topleft = (WINDOWWIDTH - 145, 150)
    DISPLAYSURF.blit(score_surf, score_rect)

    level_surf = BASICFONT.render("Level: %s" % level, True, ORANGE)
    level_rect = level_surf.get_rect()
    level_rect.topleft = (WINDOWWIDTH - 145, 180)
    DISPLAYSURF.blit(level_surf, level_rect)


def show_game_over():
    game_over_surf = pygame.Surface((WINDOWWIDTH, WINDOWHEIGHT), SRCALPHA)
    game_over_font = pygame.font.SysFont("Arial", 60, bold=True)
    press_r_font = pygame.font.SysFont("Arial", 40, bold=True)
    game_over_surf_text = game_over_font.render("GAME OVER", True, WHITE)
    press_r_surf_text = press_r_font.render("Press R to play again", True, ORANGE)
    game_over_surf_text_rect = game_over_surf_text.get_rect()
    press_r_surf_text_rect = press_r_surf_text.get_rect()
    game_over_surf_text_rect.center = (WINDOWWIDTH//2, WINDOWHEIGHT//2)
    press_r_surf_text_rect.center = (WINDOWWIDTH//2, WINDOWHEIGHT//2+60)
    game_over_surf.fill((0, 0, 0, 128))
    game_over_surf.blit(game_over_surf_text, game_over_surf_text_rect)
    game_over_surf.blit(press_r_surf_text, press_r_surf_text_rect)
    DISPLAYSURF.blit(game_over_surf, (0, 0))
    while True:
        check_for_quit()
        for event in pygame.event.get():
            if event.type == KEYUP:
                if event.key == K_r:
                    return
        
        pygame.display.update()
        FPSCLOCK.tick(FPS)


def draw_next_shape(shape):
    pygame.draw.rect(DISPLAYSURF, SKYCOLOR, (NEXT_SHAPE_POS[0]-4, NEXT_SHAPE_POS[1]-4, NEXT_SHAPE_WIDTH+8, NEXT_SHAPE_HEIGHT+8), 4)
    next_shape_surface = pygame.Surface((NEXT_SHAPE_WIDTH, NEXT_SHAPE_HEIGHT))
    
    shape_view = SHAPES[shape["shape"]][shape["rotation"]]
    width_shape = len(shape_view[0])*CELLSIZE
    height_shape = len(shape_view[1])*CELLSIZE
    x = (NEXT_SHAPE_WIDTH-width_shape)//2
    y = (NEXT_SHAPE_HEIGHT-height_shape)//2
    for row in range(len(shape_view)):
        for col in range(len(shape_view[row])):
            if shape_view[row][col] != BLANK:

                pygame.draw.rect(next_shape_surface, COLORS[shape["color"]], (x+col*CELLSIZE, y+row*CELLSIZE, CELLSIZE, CELLSIZE))
                pygame.draw.rect(next_shape_surface, LIGHTCOLORS[shape["color"]], (x+col*CELLSIZE+2, y+row*CELLSIZE+2, CELLSIZE-5, CELLSIZE-5))

    DISPLAYSURF.blit(next_shape_surface, NEXT_SHAPE_POS)

def delete_full_row(board: list[list]):
    index_of_full_rows = get_index_of_full_row(board)
    print(index_of_full_rows)
    for i in index_of_full_rows:
        empty_row = [BLANK]*BOARDWIDTH
        del board[i]
        TINY_EXPLOSION_SOUND.play()
        board.insert(0, empty_row)


def get_index_of_full_row(board: list[list]) -> list[int]:
    index_of_full_rows = []
    for i, row in enumerate(board):
        if BLANK not in row:
            index_of_full_rows.append(i)
    return index_of_full_rows


def add_to_board(shape, board):
    PLACING_SOUND.play()
    shape_view = SHAPES[shape["shape"]][shape["rotation"]]
    for row in range(len(shape_view)):
        for col in range(len(shape_view[row])):
            if shape_view[row][col] != BLANK:
                board[row+shape["y"]][col+shape["x"]] = shape["color"]


def rotate_shape(shape, direction: str):
    if direction == RIGHT:
        shape["rotation"] = (shape["rotation"] + 1) % len(SHAPES[shape["shape"]])
    elif direction == LEFT:
        shape["rotation"] = (shape["rotation"] - 1) % len(SHAPES[shape["shape"]])


def is_valid_pos(shape, board):
    shape_x, shape_y = shape["x"], shape["y"]
    shape_view = SHAPES[shape["shape"]][shape["rotation"]]
    for row in range(len(shape_view)):
        for col in range(len(shape_view[row])):
            if shape_view[row][col] != BLANK: # It means if there is something
                is_above_board = row+shape_y < 0
                if is_above_board:
                    continue
                if not is_inside((col+shape_x, row+shape_y)) :
                    return False
                if board[row+shape_y][col+shape_x] != BLANK: # It also means if there is something
                    return False
    
    return True    


def is_above_board(shape):
    shape_x, shape_y = shape["x"], shape["y"]
    shape_view = SHAPES[shape["shape"]][shape["rotation"]]
    for row in range(len(shape_view)):
        for col in range(len(shape_view[row])):
            if shape_view[row][col] != BLANK:
                is_above_board = row+shape_y < 0
                if is_above_board:
                    return True
                


def draw_shape(shape: dict):
    shape_view = SHAPES[shape["shape"]][shape["rotation"]]
    for row in range(len(shape_view)):
        for col in range(len(shape_view[row])):
            if shape_view[row][col] != BLANK:
                pygame.draw.rect(DISPLAYSURF, COLORS[shape["color"]], ((shape["x"]+col)*CELLSIZE+XMARGIN, (shape["y"]+row)*CELLSIZE+YMARGIN, CELLSIZE, CELLSIZE))
                pygame.draw.rect(DISPLAYSURF, LIGHTCOLORS[shape["color"]], ((shape["x"]+col)*CELLSIZE+XMARGIN+2, (shape["y"]+row)*CELLSIZE+YMARGIN+2, CELLSIZE-5, CELLSIZE-5))


def get_random_new_shape():
    color = random.randint(0, len(COLORS)-1) 
    shape = random.choice(list(SHAPES.keys()))
    rotation = random.randint(0, len(SHAPES[shape])-1)

    shape = {
        "shape": shape,
        "rotation": rotation,
        "color": color,
        "x": BOARDWIDTH//2-2,
        "y": -2
    }
    return shape



def move(shape, direction: str):
    if direction == DOWN:
        shape["y"] += 1
    elif direction == UP:
        shape["y"] -= 1
    elif direction == LEFT:
        shape["x"] -= 1
    elif direction == RIGHT:
        shape["x"] += 1


def is_inside(square_pos: tuple[int, int]):
    x, y = square_pos
    if 0 <= x < BOARDWIDTH and 0 <= y < BOARDHEIGHT:
        return True
    return False


def draw_board(board):
    
    for row in range(len(board)):
        for col in range(len(board[row])):
            if board[row][col] == BLANK:
                pygame.draw.rect(DISPLAYSURF, BLACK, (col*CELLSIZE+XMARGIN, row*CELLSIZE+YMARGIN, CELLSIZE-0.2, CELLSIZE-0.2))
            else:
                pygame.draw.rect(DISPLAYSURF, COLORS[board[row][col]], (col*CELLSIZE+XMARGIN, row*CELLSIZE+YMARGIN, CELLSIZE, CELLSIZE))
                pygame.draw.rect(DISPLAYSURF, LIGHTCOLORS[board[row][col]], (col*CELLSIZE+XMARGIN+2, row*CELLSIZE+YMARGIN+2, CELLSIZE-5, CELLSIZE-5))
    pygame.draw.rect(DISPLAYSURF, SKYCOLOR, (XMARGIN-4, YMARGIN-4, BOARDWIDTH*CELLSIZE+8, BOARDHEIGHT*CELLSIZE+8), 4)
    

def make_board():
    board = []
    for y in range(BOARDHEIGHT):
        row = []
        for x in range(BOARDWIDTH):
            row.append(BLANK)

        board.append(row)
    
    return board



def check_for_quit():
    if len(pygame.event.get(QUIT)) > 0:
        terminate()


def terminate():
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()