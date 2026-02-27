import curses
import random
import os

HIGHSCORE_FILE = "highscore.txt"

def load_highscore():
    if os.path.exists(HIGHSCORE_FILE):
        try:
            with open(HIGHSCORE_FILE, "r") as f:
                return int(f.read())
        except ValueError:
            return 0
    return 0

def save_highscore(score):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write(str(score))

def main(stdscr):
    # Setup
    curses.curs_set(0)  # Hide cursor
    stdscr.nodelay(1)   # Non-blocking input
    
    # Check terminal size
    sh, sw = stdscr.getmaxyx()
    grid_h, grid_w = 20, 20
    if sh < grid_h + 5 or sw < grid_w * 2 + 5:
        stdscr.nodelay(0)
        stdscr.addstr(0, 0, f"Terminal too small: {sw}x{sh}.")
        stdscr.addstr(1, 0, f"Need at least {grid_w * 2 + 5}x{grid_h + 5}.")
        stdscr.addstr(2, 0, "Press any key to exit.")
        stdscr.refresh()
        stdscr.getch()
        return

    # Center offsets
    offset_y = (sh - grid_h) // 2
    offset_x = (sw - grid_w * 2) // 2

    # UI Windows
    playfield = curses.newwin(grid_h + 2, grid_w * 2 + 2, offset_y, offset_x)
    playfield.keypad(1)
    playfield.nodelay(1)
    
    # Starting parameters
    snake = [[grid_h//2, grid_w//2], [grid_h//2, grid_w//2 - 1], [grid_h//2, grid_w//2 - 2]]
    direction = curses.KEY_RIGHT
    
    score = 0
    high_score = load_highscore()
    fps = 10

    # Colors
    curses.start_color()
    curses.init_pair(1, curses.COLOR_RED, curses.COLOR_BLACK)    # Food
    curses.init_pair(2, curses.COLOR_GREEN, curses.COLOR_BLACK)  # Snake

    def spawn_food():
        while True:
            f = [random.randint(0, grid_h - 1), random.randint(0, grid_w - 1)]
            if f not in snake:
                return f
                
    food = spawn_food()
    
    playfield.timeout(1000 // fps)

    while True:
        # Draw everything
        stdscr.clear()
        
        # Header display
        stdscr.addstr(offset_y - 2, offset_x, f"Score: {score}  High Score: {high_score}", curses.A_BOLD)
        stdscr.addstr(offset_y - 1, offset_x, "WASD/Arrows to Move | Q to Quit", curses.A_DIM)
        stdscr.refresh()
        
        playfield.clear()
        playfield.box()
        
        # Draw Food
        playfield.addch(food[0] + 1, food[1] * 2 + 1, '*', curses.color_pair(1) | curses.A_BOLD)
        
        # Draw Snake
        for idx, (sy, sx) in enumerate(snake):
            char = '@' if idx == 0 else '#'
            playfield.addch(sy + 1, sx * 2 + 1, char, curses.color_pair(2) | curses.A_BOLD)
            
        playfield.refresh()
        
        # Input
        key = playfield.getch()
        
        if key in [ord('q'), ord('Q')]:
            break
            
        new_direction = direction
        if key in [curses.KEY_UP, ord('w'), ord('W')] and direction != curses.KEY_DOWN:
            new_direction = curses.KEY_UP
        elif key in [curses.KEY_DOWN, ord('s'), ord('S')] and direction != curses.KEY_UP:
            new_direction = curses.KEY_DOWN
        elif key in [curses.KEY_LEFT, ord('a'), ord('A')] and direction != curses.KEY_RIGHT:
            new_direction = curses.KEY_LEFT
        elif key in [curses.KEY_RIGHT, ord('d'), ord('D')] and direction != curses.KEY_LEFT:
            new_direction = curses.KEY_RIGHT
            
        direction = new_direction
        
        # Movement
        head = list(snake[0])
        if direction == curses.KEY_UP:
            head[0] -= 1
        elif direction == curses.KEY_DOWN:
            head[0] += 1
        elif direction == curses.KEY_LEFT:
            head[1] -= 1
        elif direction == curses.KEY_RIGHT:
            head[1] += 1
            
        # Collision: walls
        if head[0] < 0 or head[0] >= grid_h or head[1] < 0 or head[1] >= grid_w:
            break
            
        # Collision: self
        if head in snake:
            break
            
        snake.insert(0, head)
        
        # Eating food
        if head == food:
            score += 10
            if score > high_score:
                high_score = score
            
            # Print beep using system bell
            print('\a', end='', flush=True)
            
            # Speed increase 1 tick per 50 score
            fps = min(15, 10 + (score // 50))
            playfield.timeout(1000 // fps)
            
            food = spawn_food()
        else:
            snake.pop()

    # Game Over handling
    if score > load_highscore():
        save_highscore(score)
        
    playfield.nodelay(0)
    stdscr.clear()
    
    game_over_y = sh // 2 - 2
    msg1 = "GAME OVER!"
    msg2 = f"Final Score: {score}"
    msg3 = f"High Score: {high_score}"
    msg4 = "Press any key to exit..."
    
    stdscr.addstr(game_over_y, (sw - len(msg1)) // 2, msg1, curses.color_pair(1) | curses.A_BOLD)
    stdscr.addstr(game_over_y + 1, (sw - len(msg2)) // 2, msg2)
    stdscr.addstr(game_over_y + 2, (sw - len(msg3)) // 2, msg3)
    stdscr.addstr(game_over_y + 4, (sw - len(msg4)) // 2, msg4, curses.A_DIM)
    
    stdscr.refresh()
    stdscr.getch()

if __name__ == "__main__":
    try:
        curses.wrapper(main)
    except Exception as e:
        print(f"Snake encountered an error: {e}")
