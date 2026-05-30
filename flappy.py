import curses
import time

def main(stdscr):
    stdscr.clear()
    curses.curs_set(0)
    stdscr.keypad(True)
    stdscr.nodelay(True)

    score = 0

    g = 9.81
    velocidad_y = 0.0
    pos_y = 2.0
    pos_x = 20

    max_y, max_x = stdscr.getmaxyx()

    dex = max_x - 9
    det = max_x + 15
    dec = max_x + 40

    tuberias = {
        "par1": dex,
        "par2": det,
        "par3": dec
    }

    corriendo = True

    while corriendo:
        stdscr.clear()

        tuberias["par1"] -= 1
        tuberias["par2"] -= 1
        tuberias["par3"] -= 1

      
        if tuberias["par1"] < 9:
            tuberias["par1"] = max_x + 20
            score += 1

        if tuberias["par2"] < 9:
            tuberias["par2"] = max_x + 20
            score += 1

        if tuberias["par3"] < 9:
            tuberias["par3"] = max_x + 20
            score += 1

        suelo_y = max_y - 3

        tecla = stdscr.getch()

        if tecla == ord('q'):           
            corriendo = False
        elif tecla == ord('w'):
            velocidad_y = -6.0

        dt = 0.03

        velocidad_y += g * dt
        pos_y += velocidad_y * dt

        if pos_y > 20: 
            pos_y = 20
            velocidad_y = 0.0

        if pos_y > suelo_y: 
            pos_y = suelo_y
            velocidad_y = 0.0

        for x in range(max_x - 1):
            stdscr.addstr(max_y - 2, x, "=")

        if (pos_x + 3 >= tuberias["par1"]) and (pos_x <= tuberias["par1"] + 8):
            if (pos_y >= max_y - 7) or (pos_y <= max_y - 12):
                corriendo = False

        if (pos_x + 3 >= tuberias["par2"]) and (pos_x <= tuberias["par2"] + 8):
            if (pos_y >= max_y - 7) or (pos_y <= max_y - 12):
                corriendo = False

        if (pos_x + 3 >= tuberias["par3"]) and (pos_x <= tuberias["par3"] + 8):
            if (pos_y >= max_y - 7) or (pos_y <= max_y - 12):
                corriendo = False

        def down(dexc):
            
            if dexc < max_x - 8:
                stdscr.addstr(max_y - 7, dexc, "========")
                stdscr.addstr(max_y - 6, dexc, "|    |")
                stdscr.addstr(max_y - 5, dexc, "|    |")
                stdscr.addstr(max_y - 4, dexc, "|    |")
                stdscr.addstr(max_y - 3, dexc, "|    |")

        def up(dext):
            if dext < max_x - 8:
                stdscr.addstr(max_y - 16, dext, "|    |")
                stdscr.addstr(max_y - 15, dext, "|    |")
                stdscr.addstr(max_y - 14, dext, "|    |")
                stdscr.addstr(max_y - 13, dext, "|    |")
                stdscr.addstr(max_y - 12, dext, "========")

        down(tuberias["par1"])
        up(tuberias["par1"])

        down(tuberias["par2"])
        up(tuberias["par2"])

        down(tuberias["par3"])
        up(tuberias["par3"])

        stdscr.addstr(int(pos_y), pos_x, "=°>")

        stdscr.addstr(max_y - 16, 1, f"Score: {score}") 
        
        stdscr.refresh()
        
        time.sleep(0.03)

curses.wrapper(main)
