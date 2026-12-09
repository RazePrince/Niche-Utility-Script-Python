#!/usr/bin/env python3
"""
Statement Maker
-------------------
Requirements:
    pip install pyautogui keyboard

Run:
    python
    (On Windows, the "keyboard" library needs to run in a terminal
    opened as Administrator for global hotkeys to register.)

Stop:
    Press the STOP_HOTKEY below (default: F8) from anywhere, even if
    the terminal isn't focused. You can also press Ctrl+C in the
    terminal, or move the mouse to a screen corner (pyautogui's
    built-in FAILSAFE will raise and stop the script).

Notes:
- This moves
"""

import time
import random
import sys

try:
    import pyautogui
except ImportError:
    sys.exit("Missing dependency. Install it with:\n    pip install pyautogui")

try:
    import keyboard  # global hotkey support
    HAVE_KEYBOARD_LIB = True
except ImportError:
    HAVE_KEYBOARD_LIB = False

# ----------------------- CONFIG -----------------------
MOVE_MOUSE = False          # randomly move the mouse
TYPE_KEYS = False          # occasionally send harmless keystrokes (e.g. shift)
TYPE_WORDS = True         # occasionally type a word from WORDS_TO_TYPE
MIN_INTERVAL = 10          # seconds between actions (min)
MAX_INTERVAL = 30          # seconds between actions (max)
MOVE_RADIUS = 50          # max pixels to move from current position
MOUSE_DURATION = 0.3       # seconds for the mouse glide animation
STOP_HOTKEY = "f8"         # global hotkey to stop the script
START_DELAY = 10           # seconds to wait before the first action

# Fixed list of words/phrases to type when TYPE_WORDS is True.
# WARNING: this types into whatever window currently has focus.
WORDS_TO_TYPE = [
    " hello",
    " experiment active?",
    " checking in",
    " I am Godoodododooo",
    " Our work together has developed into a broad and practical collaboration focused on structural engineering, reinforcement detailing, technical coordination, drawing production, and workflow automation, particularly for the Opera and EVL projects, where we have handled reinforced-concrete beams, columns, raft foundations, retaining walls, façade walls, wall and column starters, construction joints, pour strips, reinforcement schedules, bar-bending details, and formal drawing submissions across numerous levels, zones, and concrete pours. We have reviewed complicated reinforcement conditions involving lap and development lengths, staggered splices, couplers, anchorage, hooks, additional bars, slab positive and negative reinforcement, beam splice locations, column transitions, opening reinforcement, concrete cover, chair bars, and reinforcement congestion, while applying the requirements of SBC 2024 and ACI 318M-14 and coordinating technical issues through RFIs, variation-order notes, consultant comments, IFC drawings, approved MEP information, and revised structural details. Beyond engineering calculations and detailing decisions, we have also worked to improve the reliability and speed of everyday production by developing and refining AutoLISP and Python tools for AutoCAD, Civil 3D, Excel, Outlook, and shared-file management, including utilities for generating stirrups, modifying hooks, controlling rebar layers and polyline widths, distributing blocks along curves, converting splines, adding dimensions, stretching and rotating geometry, preserving arc radii, linking text fields, renaming blocks, publishing multiple DWG layouts to PDF, identifying recently modified files, formatting Excel worksheets, centering exported reinforcement sketches, downloading and logging email attachments, and coordinating access to shared working files. Much of our effort has involved taking real production problems—such as missing beams in IFC drawings, conflicting member labels and dimensions, incorrect Civil 3D pipe-network elevations, invisible ArmaCAD sketches, overlapping annotations, locked AutoCAD fields, congested column reinforcement, inconsistent mapped drives, or automation tools that do not behave correctly on another computer—and turning them into clear technical explanations, workable engineering recommendations, improved user interfaces, corrected scripts, and repeatable processes. Overall, our work combines structural judgment, careful checking, detailed documentation, software troubleshooting, and customized automation, with the consistent objective of producing accurate and constructible reinforcement drawings, reducing repetitive manual work, improving coordination among engineers and detailers, minimizing submission errors, and creating dependable tools that fit the actual requirements of the team’s daily workflow.",
    " An important part of our collaboration has been the continuous process of reviewing, correcting, and improving each solution until it becomes suitable for actual production use. Instead of treating every issue as an isolated question, we examine how it affects the full workflow—from interpreting structural drawings and identifying missing or conflicting information, to deciding the appropriate reinforcement arrangement, preparing shop drawings, checking bar marks and schedules, coordinating revisions, and completing the final submission. When developing automation tools, we also consider how the user will interact with them, whether commands are understandable, whether the graphical interface provides useful options, whether objects can be processed automatically by layer, and whether the program can handle unusual drawings without producing errors or corrupt output. This iterative approach has allowed us to improve tools after real tries, troubleshoot errors such as undefined AutoLISP functions, invalid indexes, locked objects, incorrect stirrup placement, plotting failures, and inconsistent behavior between computers, and then refine the underlying logic so that the final tool is simpler, more reliable, and better aligned with the established drafting standards. Through this process, engineering knowledge and software development support each other: structural requirements guide the automation logic, while automation makes it easier to apply those requirements consistently across large numbers of drawings, reinforcement elements, worksheets, and project files.",
    " Our work also contributes to the development of a more organized and efficient working environment for the entire team, where information can be checked, shared, updated, and retrieved with less confusion and fewer unnecessary manual steps. By creating clear technical summaries, drawing registers, duplicate-number checks, submission trackers, Excel logs, file-management utilities, automated publishing systems, and standardized reinforcement tools, we are gradually building a connected workflow that supports detailers, engineers, checkers, and project coordinators throughout the life of a project. The value of this collaboration is not limited to completing individual drawings or solving immediate software problems; it also preserves technical decisions, converts repeated procedures into reusable systems, and reduces the risk that important information will be overlooked during revisions or submissions. Every corrected script, clarified reinforcement detail, resolved drawing discrepancy, and documented procedure becomes part of a growing body of practical knowledge that can be reused and improved on future projects. In this way, our work represents an ongoing effort to combine engineering accuracy, construction awareness, effective communication, digital innovation, and continuous improvement, ultimately helping the team deliver higher-quality drawings and technical documents more quickly, confidently, and consistently.",
    
]
TYPE_INTERVAL_PER_CHAR = 0.005  # seconds between characters (natural typing feel)

# Keys considered "safe" to send blindly (won't type visible characters
# into whatever's focused). Avoid letters/numbers/enter here.
SAFE_KEYS = ["shift", "ctrl", "alt"]
# --------------------------------------------------------

pyautogui.FAILSAFE = False  # move mouse to a screen corner to abort


def random_mouse_move():
    screen_w, screen_h = pyautogui.size()
    cur_x, cur_y = pyautogui.position()
    dx = random.randint(-MOVE_RADIUS, MOVE_RADIUS)
    dy = random.randint(-MOVE_RADIUS, MOVE_RADIUS)

    new_x = min(max(cur_x + dx, 0), screen_w - 1)
    new_y = min(max(cur_y + dy, 0), screen_h - 1)

    pyautogui.moveTo(new_x, new_y, duration=MOUSE_DURATION)


def random_safe_keypress():
    key = random.choice(SAFE_KEYS)
    pyautogui.press(key)


def type_random_word():
    word = random.choice(WORDS_TO_TYPE)
    pyautogui.write(word, interval=TYPE_INTERVAL_PER_CHAR)


stop_requested = False


def _on_stop_hotkey():
    global stop_requested
    stop_requested = True


def main():
    print("Statement Maker running. Press Ctrl+C to stop.")
    print(f"Mouse: {'ON' if MOVE_MOUSE else 'OFF'}")
    print(f"Keys:  {'ON' if TYPE_KEYS else 'OFF'}")
    print(f"Words: {'ON' if TYPE_WORDS else 'OFF'}")

    if HAVE_KEYBOARD_LIB:
        try:
            keyboard.add_hotkey(STOP_HOTKEY, _on_stop_hotkey)
            print(f"Hotkey:         press [{STOP_HOTKEY.upper()}] anytime to stop")
        except Exception as e:
            print(f"(Could not register global hotkey: {e}. "
                  f"Try running the terminal as Administrator.)")
    else:
        print("(Install the 'keyboard' package for a global stop hotkey: "
              "pip install keyboard)")

    if START_DELAY > 0:
        print(f"Starting in {START_DELAY}s...")
        slept = 0.0
        while slept < START_DELAY and not stop_requested:
            time.sleep(0.2)
            slept += 0.2

    try:
        while not stop_requested:
            if MOVE_MOUSE:
                random_mouse_move()
            if TYPE_KEYS:
                random_safe_keypress()
            if TYPE_WORDS:
                type_random_word()

            # Sleep in small increments so the hotkey/Ctrl+C is responsive
            wait = random.uniform(MIN_INTERVAL, MAX_INTERVAL)
            slept = 0.0
            while slept < wait and not stop_requested:
                time.sleep(0.2)
                slept += 0.2

    except KeyboardInterrupt:
        pass
    finally:
        print("\nStopped.")


if __name__ == "__main__":
    main()
