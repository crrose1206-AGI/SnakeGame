import gradio as gr
import numpy as np
from snake_game import SnakeGame

# Neon color palette
NEON_BG = "#181825"
NEON_SNAKE = "#00fff7"
NEON_FOOD = "#ff00c8"
NEON_GRID = "#22223b"
NEON_TEXT = "#39ff14"
NEON_BTN = "#00fff7"
NEON_BTN_ACTIVE = "#ff00c8"

# Direction mapping
DIRS = {
    'up': (0, -1),
    'down': (0, 1),
    'left': (-1, 0),
    'right': (1, 0)
}
WASD_MAP = {'w': 'up', 'a': 'left', 's': 'down', 'd': 'right'}

# Game instance
GAME = SnakeGame(grid_size=20)

# Render grid as RGB image
def render_grid(state):
    grid = np.full((GAME.grid_size, GAME.grid_size, 3), [24, 24, 37], dtype=np.uint8)  # NEON_BG
    for x, y in state['snake']:
        grid[y, x] = [0, 255, 247]  # NEON_SNAKE
    fx, fy = state['food']
    grid[fy, fx] = [255, 0, 200]  # NEON_FOOD
    return grid

# Main game loop step

def game_step(direction, wasd, pause, reset):
    global GAME
    if reset:
        GAME.reset()
    if pause:
        GAME.toggle_pause()
    if wasd:
        key = wasd.lower()
        if key in WASD_MAP:
            GAME.set_direction(DIRS[WASD_MAP[key]])
    elif direction:
        GAME.set_direction(DIRS[direction])
    GAME.step()
    state = GAME.get_state()
    img = render_grid(state)
    return img, f"Score: {state['score']} | High Score: {state['high_score']}", state['game_over'], state['paused']

# Gradio UI
with gr.Blocks(theme=gr.themes.Base(), css=f"""
body {{ background: {NEON_BG}; }}
.gradio-container {{ color: {NEON_TEXT}; }}
.neon-btn {{ background: {NEON_BTN}; color: {NEON_BG}; border: 2px solid {NEON_BTN_ACTIVE}; box-shadow: 0 0 10px {NEON_BTN_ACTIVE}; }}
.neon-btn:active {{ background: {NEON_BTN_ACTIVE}; }}
""") as demo:
    gr.Markdown("# 🐍 Neon Snake Game", elem_id="title")
    img = gr.Image(label="Game", interactive=False)
    score = gr.Textbox(label="Score", interactive=False)
    game_over = gr.Textbox(label="Game Over", interactive=False)
    paused = gr.Textbox(label="Paused", interactive=False)
    with gr.Row():
        up = gr.Button("⬆️", elem_classes=["neon-btn"])
    with gr.Row():
        left = gr.Button("⬅️", elem_classes=["neon-btn"])
        down = gr.Button("⬇️", elem_classes=["neon-btn"])
        right = gr.Button("➡️", elem_classes=["neon-btn"])
    wasd = gr.Textbox(label="WASD Input", placeholder="Type w/a/s/d and press Enter")
    with gr.Row():
        pause = gr.Button("Pause/Resume", elem_classes=["neon-btn"])
        reset = gr.Button("Reset", elem_classes=["neon-btn"])

    def update(direction=None, wasd=None, pause=False, reset=False):
        img, score_text, over, paused_state = game_step(direction, wasd, pause, reset)
        return img, score_text, "Yes" if over else "", "Yes" if paused_state else ""

    up.click(lambda: update("up"), outputs=[img, score, game_over, paused])
    down.click(lambda: update("down"), outputs=[img, score, game_over, paused])
    left.click(lambda: update("left"), outputs=[img, score, game_over, paused])
    right.click(lambda: update("right"), outputs=[img, score, game_over, paused])
    wasd.submit(lambda x: update(wasd=x), inputs=[wasd], outputs=[img, score, game_over, paused])
    pause.click(lambda: update(pause=True), outputs=[img, score, game_over, paused])
    reset.click(lambda: update(reset=True), outputs=[img, score, game_over, paused])

    # Timer-driven loop
    def timer_fn():
        img, score_text, over, paused_state = game_step(None, None, False, False)
        return img, score_text, "Yes" if over else "", "Yes" if paused_state else ""
    demo.load(timer_fn, every=0.2, outputs=[img, score, game_over, paused])

demo.launch()
