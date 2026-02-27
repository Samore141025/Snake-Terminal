import curses
import random
import sys
import json
import os
import time
import winsound # For Windows sound effects

# Constants
HIGH_SCORE_FILE = "highscore.json"

def play_sound(freq, duration):
    """Play a sound effect on Windows."""
    try:
        winsound.Beep(freq, duration)
    except:
        pass

def load_high_score():
    if os.path.exists(HIGH_SCORE_FILE):
        try:
            with open(HIGH_SCORE_FILE, 'r') as f:
                data = json.load(f)
                return data.get("high_score", 0)
        except:
            return 0
    return 0

def save_high_score(score):
    current_high = load_high_score()
    if score > current_high:
        try:
            with open(HIGH_SCORE_FILE, 'w') as f:
                json.dump({"high_score": score, "date": time.strftime("%Y-%m-%d %H:%M:%S")}, f)
        except:
            pass

def draw_menu(stdscr):
    sh, sw = stdscr.getmaxyx()
    current_selection = 0
    options = ["START MISSION", "VIEW MANUAL", "EXIT SYSTEM"]
    
    # Animation variables
    frame = 0
    stdscr.nodelay(1)
    
    # Initialize background "Matrix" particles
    particles = []
    for _ in range(25):
        particles.append({
            'x': random.randint(0, sw - 1),
            'y': random.randint(0, sh - 1),
            'speed': random.uniform(0.2, 0.5),
            'char': random.choice(['0', '1', '.', '*', ' '])
        })
    
    while True:
        stdscr.erase() # Use erase instead of clear to reduce flicker
        
        # 1. Draw Dynamic Background
        for p in particles:
            p['y'] += p['speed']
            if p['y'] >= sh:
                p['y'] = 0
                p['x'] = random.randint(0, sw - 1)
            
            try:
                stdscr.addch(int(p['y']), int(p['x']), p['char'], curses.A_DIM | curses.color_pair(1))
            except: pass

        # 2. Draw Title with Color cycling
        if curses.has_colors():
            colors = [1, 4, 3, 4] 
            color_idx = (frame // 5) % len(colors)
            title_attr = curses.color_pair(colors[color_idx]) | curses.A_BOLD
        else:
            title_attr = curses.A_BOLD
        
        offset = int(1 * (frame % 8 > 4)) 
        title = [
            r"  ____  _   _    _    _  _______ ",
            r" / ___|| \ | |  / \  | |/ / ____|",
            r" \___ \|  \| | / _ \ | ' /|  _|  ",
            r"  ___) | |\  |/ ___ \| . \| |___ ",
            r" |____/|_| \_/_/   \_\_|\_\_____|",
            r"                                 "
        ]
        
        for i, line in enumerate(title):
            if sh > i + 5:
                try: stdscr.addstr(i + 2, (sw - len(line)) // 2 + offset, line, title_attr)
                except: pass
                
        # 3. Draw High Score Section
        high_score = load_high_score()
        hs_text = f" 🏆 HALL OF FAME: {high_score} 🏆 "
        try:
            stdscr.addstr(sh // 2, (sw - len(hs_text)) // 2, hs_text, curses.color_pair(3) | curses.A_BOLD)
            stdscr.addstr(sh // 2 + 1, (sw - 30) // 2, "══════════════════════════════", curses.A_DIM)
        except: pass

        # 4. Draw Menu Options - Centralized
        for i, opt in enumerate(options):
            y = sh // 2 + 4 + i
            if i == current_selection:
                text = f">  {opt}  <"
                x = (sw - len(text)) // 2
                try: stdscr.addstr(y, x, text, curses.A_REVERSE | curses.color_pair(4) | curses.A_BOLD)
                except: pass
            else:
                text = f"   {opt}   "
                x = (sw - len(text)) // 2
                try: stdscr.addstr(y, x, text, curses.A_NORMAL)
                except: pass
            
        stdscr.refresh()
        
        key = stdscr.getch()
        if key == curses.KEY_UP:
            current_selection = (current_selection - 1) % len(options)
            play_sound(500, 30)
        elif key == curses.KEY_DOWN:
            current_selection = (current_selection + 1) % len(options)
            play_sound(500, 30)
        elif key in [curses.KEY_ENTER, 10, 13]:
            play_sound(800, 100)
            stdscr.nodelay(0)
            if current_selection == 0: return "PLAY"
            if current_selection == 1: return "MANUAL"
            if current_selection == 2: return "QUIT"
        elif key == 27:
            return "QUIT"
            
        time.sleep(0.04) # Slightly faster for background smoothness
        frame += 1

def show_manual(stdscr):
    sh, sw = stdscr.getmaxyx()
    stdscr.clear()
    stdscr.nodelay(0) # Blocking input for manual
    window = curses.newwin(sh, sw, 0, 0)
    window.box()
    
    lines = [
        "--- SNAKE PRO: OPERATOR MANUAL ---",
        "",
        "1. OBJECTIVE: Consume code segments () to grow.",
        "2. DANGER: Touching WALLS or YOURSELF results in DEATH.",
        "3. POWER-UPS: Collecting (⚡) grants SLOW-MOTION duration.",
        "4. LEVELS: Every 50 points, baseline speed increases.",
        "",
        "CONTROLS:",
        " - ARROW KEYS : Movement & Menu Navigation",
        " - ENTER      : Select Menu Option",
        " - SPACE / P  : Pause System Mid-Mission",
        " - ESC        : Quit to Main Frame / Exit",
        "",
        "Press any key to return..."
    ]
    
    for i, line in enumerate(lines):
        try:
            attr = curses.color_pair(4) | curses.A_BOLD if i == 0 else curses.A_NORMAL
            window.addstr(i + 2, (sw - len(line)) // 2, line, attr)
        except: pass
    
    window.refresh()
    window.getch()

def game_loop(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(1)
    sh, sw = stdscr.getmaxyx()
    window = curses.newwin(sh, sw, 0, 0)
    window.keypad(1)
    
    # Speed & Progression
    base_speed = 110
    level = 1
    window.timeout(base_speed)

    # Grid settings - Handle terminal size
    if sw < 40 or sh < 15:
        stdscr.clear()
        stdscr.addstr(sh//2, (sw-20)//2, "Screen too small!")
        stdscr.refresh()
        time.sleep(2)
        return

    max_logical_x = (sw - 2) // 2
    snake_x, snake_y = sw // 4, sh // 2
    snake = [[snake_y, snake_x], [snake_y, snake_x - 1], [snake_y, snake_x - 2]]

    food = [random.randint(2, sh - 3), random.randint(2, max_logical_x - 1)]
    powerup = None
    powerup_active_until = 0
    
    color_snake = curses.color_pair(1) | curses.A_BOLD
    color_food = curses.color_pair(2) | curses.A_BOLD
    color_ui = curses.color_pair(3) | curses.A_BOLD
    color_pwr = curses.color_pair(4) | curses.A_BOLD
    color_grid = curses.A_DIM

    key = curses.KEY_RIGHT
    score = 0
    paused = False

    def draw_grid():
        for y in range(1, sh - 1):
            for x in range(1, max_logical_x + 1):
                try: window.addstr(y, x * 2, ". ", color_grid)
                except: pass

    window.clear()
    draw_grid()

    while True:
        next_key = window.getch()
        
        if next_key != -1:
            if next_key in [ord('p'), ord('P'), ord(' ')]:
                paused = not paused
                play_sound(400, 50)
            elif next_key == 27: break
            elif not paused:
                if next_key in [curses.KEY_UP, curses.KEY_DOWN, curses.KEY_LEFT, curses.KEY_RIGHT]:
                    if (key == curses.KEY_UP and next_key != curses.KEY_DOWN) or \
                       (key == curses.KEY_DOWN and next_key != curses.KEY_UP) or \
                       (key == curses.KEY_LEFT and next_key != curses.KEY_RIGHT) or \
                       (key == curses.KEY_RIGHT and next_key != curses.KEY_LEFT):
                        key = next_key

        if paused:
            msg = " [ SYSTEM PAUSED ] "
            try: window.addstr(sh // 2, (sw - len(msg)) // 2, msg, curses.A_REVERSE | color_ui | curses.A_BOLD)
            except: pass
            window.refresh()
            continue

        # Power-up Logic
        is_slow_mo = time.time() < powerup_active_until
        current_timeout = 160 if is_slow_mo else max(45, base_speed - (level * 6))
        window.timeout(current_timeout)

        # Move snake
        new_head = [snake[0][0], snake[0][1]]
        if key == curses.KEY_DOWN: new_head[0] += 1
        elif key == curses.KEY_UP: new_head[0] -= 1
        elif key == curses.KEY_LEFT: new_head[1] -= 1
        elif key == curses.KEY_RIGHT: new_head[1] += 1

        # REAL GAME RULES: Wall Collision = Death
        if (new_head[0] <= 0 or new_head[0] >= sh - 1 or 
            new_head[1] <= 0 or (new_head[1] * 2) >= sw - 1 or 
            new_head in snake):
            
            play_sound(200, 400) # Death sound
            save_high_score(score)
            
            # Game Over Flash
            window.attron(curses.color_pair(2) | curses.A_REVERSE)
            window.box()
            window.refresh()
            time.sleep(0.15)
            window.attroff(curses.A_REVERSE)
            
            window.nodelay(0)
            msg1, msg2 = " ! CRITICAL FAILURE ! ", f" FINAL SCORE: {score} "
            try:
                window.addstr(sh // 2 - 1, (sw - len(msg1)) // 2, msg1, curses.color_pair(2) | curses.A_REVERSE | curses.A_BOLD)
                window.addstr(sh // 2, (sw - len(msg2)) // 2, msg2, color_ui | curses.A_BOLD)
                window.addstr(sh // 2 + 2, (sw - 22) // 2, " PRESS ANY KEY TO EXIT ", curses.A_DIM)
            except: pass
            window.refresh()
            window.getch()
            return

        snake.insert(0, new_head)

        # Eating Food Animation & Sound
        if snake[0] == food:
            score += 10
            level = (score // 50) + 1
            play_sound(1200, 40) 
            
            # Flash UI for eat event
            window.attron(curses.A_REVERSE | color_food)
            try: window.addstr(0, 0, " ") # Tiny flash
            except: pass
            window.refresh()
            time.sleep(0.01)
            window.attroff(curses.A_REVERSE)

            food = None
            while food is None:
                nf = [random.randint(1, sh - 2), random.randint(1, max_logical_x)]
                if nf not in snake: food = nf
            
            if random.random() < 0.15 and powerup is None:
                powerup = [random.randint(2, sh - 3), random.randint(2, max_logical_x - 1)]
        else:
            if powerup and snake[0] == powerup:
                score += 5
                play_sound(1600, 60)
                powerup_active_until = time.time() + 7
                powerup = None
            else:
                tail = snake.pop()
                try: window.addstr(tail[0], tail[1] * 2, ". ", color_grid)
                except: pass

        # Draw UI
        window.attron(color_ui)
        window.box()
        # Prominent Level/Score/HI section
        status_bar = f" LVL: {level} | SCORE: {score} | HI: {load_high_score()} "
        try: window.addstr(0, (sw - len(status_bar)) // 2, status_bar, color_ui | curses.A_BOLD)
        except: pass
        
        if is_slow_mo:
            rem = int(powerup_active_until - time.time())
            try: window.addstr(sh-1, 2, f" SECURITY BYPASS: {rem}s SLOW-MO ", color_pwr | curses.A_BOLD)
            except: pass
        window.attroff(color_ui)

        # Draw Entities
        try: window.addstr(food[0], food[1] * 2, "()", color_food)
        except: pass
        if powerup:
            try: window.addstr(powerup[0], powerup[1] * 2, "⚡", color_pwr)
            except: pass

        # Draw snake
        for i, pos in enumerate(snake):
            try:
                if i == 0: char = "@@" # Head
                elif i == len(snake) - 1: char = "::" # Tail
                else: char = "[]" # Body
                
                attr = color_pwr if is_slow_mo else color_snake
                window.addstr(pos[0], pos[1] * 2, char, attr)
            except: pass

        window.refresh()

def main(stdscr):
    # Initialize colors with better checks
    if curses.has_colors():
        curses.start_color()
        curses.use_default_colors()
        curses.init_pair(1, curses.COLOR_GREEN, -1)   # Snake
        curses.init_pair(2, curses.COLOR_RED, -1)     # Danger/Food
        curses.init_pair(3, curses.COLOR_YELLOW, -1)  # UI Highlight
        curses.init_pair(4, curses.COLOR_CYAN, -1)    # Title/Powerup
    
    while True:
        choice = draw_menu(stdscr)
        if choice == "PLAY":
            game_loop(stdscr)
        elif choice == "MANUAL":
            show_manual(stdscr)
        else:
            break

if __name__ == '__main__':
    try:
        curses.wrapper(main)
    except Exception as e:
        print(f"\n[!] TERMINAL ERROR: {e}")
        sys.exit(1)
