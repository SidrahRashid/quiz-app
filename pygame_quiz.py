import pygame
import sys
import random

# Initialize Pygame
pygame.init()
width = 1000
height = 800
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Quiz Game")

# Load and scale background image
try:
    background_img = pygame.image.load("image.png")
    background_img = pygame.transform.scale(background_img, (width, height))
except:
    background_img = pygame.Surface((width, height))
    background_img.fill((0, 0, 0))

# Load font
try:
    font = pygame.font.Font("Lobster-Regular.ttf", 40)
except:
    font = pygame.font.Font(None, 40)

# Load sounds
try:
    correct_sound = pygame.mixer.Sound("correct.wav")
    wrong_sound = pygame.mixer.Sound("wrong.wav")
    click_sound = pygame.mixer.Sound("click.wav")
except:
    correct_sound = wrong_sound = click_sound = None

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BUTTON_COLOR = (0, 128, 255)
CORRECT_COLOR = (0, 200, 0)
WRONG_COLOR = (200, 0, 0)

# Embedded quiz data
questions = [
    {"question": "What is the capital of France?", "options": ["Berlin", "Madrid", "Paris"], "answer": "Paris"},
    {"question": "Which planet is known as the Red Planet?", "options": ["Mars", "Jupiter", "Saturn"], "answer": "Mars"},
    {"question": "Who wrote 'Romeo and Juliet'?", "options": ["Shakespeare", "Hemingway", "Dickens"], "answer": "Shakespeare"},
    {"question": "What is the square root of 64?", "options": ["6", "8", "10"], "answer": "8"},
    {"question": "What is the chemical symbol for water?", "options": ["O2", "H2O", "CO2"], "answer": "H2O"},
    {"question": "Who painted the Mona Lisa?", "options": ["Van Gogh", "Picasso", "Da Vinci"], "answer": "Da Vinci"},
    {"question": "Which is the largest mammal?", "options": ["Elephant", "Blue Whale", "Giraffe"], "answer": "Blue Whale"},
    {"question": "What language is spoken in Brazil?", "options": ["Spanish", "Portuguese", "French"], "answer": "Portuguese"},
    {"question": "What gas do plants absorb?", "options": ["Oxygen", "Nitrogen", "Carbon Dioxide"], "answer": "Carbon Dioxide"},
    {"question": "What is 9 x 7?", "options": ["63", "72", "56"], "answer": "63"},
    {"question": "Which ocean is the largest?", "options": ["Atlantic", "Pacific", "Indian"], "answer": "Pacific"},
    {"question": "Which country hosted the 2016 Olympics?", "options": ["China", "Brazil", "USA"], "answer": "Brazil"},
    {"question": "Which instrument has keys, pedals, and strings?", "options": ["Guitar", "Piano", "Flute"], "answer": "Piano"},
    {"question": "What is the main ingredient in guacamole?", "options": ["Avocado", "Tomato", "Onion"], "answer": "Avocado"},
    {"question": "What is the hardest natural substance?", "options": ["Gold", "Iron", "Diamond"], "answer": "Diamond"},
]

random.shuffle(questions)

# Game state
state = "start"  # can be 'start', 'quiz', or 'end'

current_question = 0
score = 0
option_rects = []
selected_option = None
feedback_color = None
selection_time = 0

def draw_text_wrapped(surface, text, font, color, rect, line_spacing=5):
    words = text.split(' ')
    lines = []
    current_line = ''
    for word in words:
        test_line = current_line + word + ' '
        if font.size(test_line)[0] <= rect.width:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word + ' '
    lines.append(current_line)

    y = rect.top
    for line in lines:
        text_surface = font.render(line.strip(), True, color)
        surface.blit(text_surface, (rect.left, y))
        y += font.get_linesize() + line_spacing

def draw_start_screen():
    screen.blit(background_img, (0, 0))
    title = font.render("Welcome to the Quiz Game!", True, WHITE)
    screen.blit(title, (width//2 - title.get_width()//2, 200))

    start_btn = pygame.Rect(width//2 - 100, 400, 200, 60)
    pygame.draw.rect(screen, BUTTON_COLOR, start_btn, border_radius=12)

    start_text = font.render("Start", True, WHITE)
    screen.blit(start_text, (start_btn.x + 50, start_btn.y + 10))

    return start_btn

def draw_question():
    screen.blit(background_img, (0, 0))
    question = questions[current_question]

    q_num = font.render(f"Question {current_question + 1} of {len(questions)}", True, WHITE)
    screen.blit(q_num, (150, 140))

    draw_text_wrapped(screen, question["question"], font, WHITE, pygame.Rect(150, 200, 700, 100))

    option_rects.clear()
    for i, option in enumerate(question["options"]):
        rect = pygame.Rect(150, 320 + i * 70, 600, 50)
        color = BUTTON_COLOR
        if selected_option == option:
            color = feedback_color
        pygame.draw.rect(screen, color, rect, border_radius=12)
        text_surface = font.render(option, True, WHITE)
        screen.blit(text_surface, (rect.x + 15, rect.y + 10))
        option_rects.append((rect, option))

def draw_end_screen():
    screen.blit(background_img, (0, 0))
    msg = f"Quiz Over! Your Score: {score} / {len(questions)}"
    msg_surface = font.render(msg, True, WHITE)
    screen.blit(msg_surface, (300, 300))

    retry_btn = pygame.Rect(300, 400, 150, 50)
    quit_btn = pygame.Rect(500, 400, 150, 50)

    pygame.draw.rect(screen, CORRECT_COLOR, retry_btn, border_radius=10)
    pygame.draw.rect(screen, WRONG_COLOR, quit_btn, border_radius=10)

    retry_text = font.render("Retry", True, WHITE)
    quit_text = font.render("Quit", True, WHITE)
    screen.blit(retry_text, (retry_btn.x + 40, retry_btn.y + 10))
    screen.blit(quit_text, (quit_btn.x + 40, quit_btn.y + 10))

    return retry_btn, quit_btn

# Game loop
running = True
start_btn = None
retry_btn, quit_btn = None, None

while running:
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if state == "start":
                if start_btn and start_btn.collidepoint(event.pos):
                    if click_sound: click_sound.play()
                    state = "quiz"
            elif state == "quiz":
                if not selected_option:
                    for rect, option in option_rects:
                        if rect.collidepoint(event.pos):
                            correct_answer = questions[current_question]["answer"]
                            selected_option = option
                            selection_time = pygame.time.get_ticks()
                            if option == correct_answer:
                                feedback_color = CORRECT_COLOR
                                score += 1
                                if correct_sound: correct_sound.play()
                            else:
                                feedback_color = WRONG_COLOR
                                if wrong_sound: wrong_sound.play()
            elif state == "end":
                if retry_btn and retry_btn.collidepoint(event.pos):
                    if click_sound: click_sound.play()
                    current_question = 0
                    score = 0
                    random.shuffle(questions)
                    selected_option = None
                    feedback_color = None
                    selection_time = 0
                    state = "quiz"
                elif quit_btn and quit_btn.collidepoint(event.pos):
                    if click_sound: click_sound.play()
                    running = False

    if state == "start":
        start_btn = draw_start_screen()
    elif state == "quiz":
        draw_question()
        if selected_option and pygame.time.get_ticks() - selection_time > 700:
            current_question += 1
            selected_option = None
            feedback_color = None
            selection_time = 0
            if current_question >= len(questions):
                state = "end"
    elif state == "end":
        retry_btn, quit_btn = draw_end_screen()

    pygame.display.flip()

pygame.quit()