import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rock Paper Scissors")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
LIGHT_BLUE = (173, 216, 230)
GRAY = (200, 200, 200)

# Font
font = pygame.font.SysFont(None, 36)

# Choices
choices = ["rock", "paper", "scissors"]
results = {
    ("rock", "scissors"): "You win!",
    ("scissors", "paper"): "You win!",
    ("paper", "rock"): "You win!",
    ("scissors", "rock"): "Computer wins!",
    ("paper", "scissors"): "Computer wins!",
    ("rock", "paper"): "Computer wins!",
}


# Button class
class Button:
    def __init__(self, x, y, w, h, text):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text

    def draw(self, screen):
        pygame.draw.rect(screen, LIGHT_BLUE, self.rect)
        pygame.draw.rect(screen, BLACK, self.rect, 2)
        text_surf = font.render(self.text.capitalize(), True, BLACK)
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)


# Create buttons
buttons = [
    Button(50, 300, 150, 50, "rock"),
    Button(225, 300, 150, 50, "paper"),
    Button(400, 300, 150, 50, "scissors"),
]

# Game variables
user_choice = None
computer_choice = None
result = None

# Main loop
running = True
while running:
    screen.fill(WHITE)

    # Draw instructions
    title = font.render("Choose Rock, Paper or Scissors", True, BLACK)
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 30))

    # Draw buttons
    for button in buttons:
        button.draw(screen)

    # Display choices and result
    if user_choice:
        user_text = font.render(f"You chose: {user_choice}", True, BLACK)
        comp_text = font.render(f"Computer chose: {computer_choice}", True, BLACK)
        result_text = font.render(result, True, BLACK)

        screen.blit(user_text, (50, 100))
        screen.blit(comp_text, (50, 140))
        screen.blit(result_text, (50, 180))

    # Event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            sys.exit()

        elif event.type == pygame.MOUSEBUTTONDOWN:
            for button in buttons:
                if button.is_clicked(event.pos):
                    user_choice = button.text
                    computer_choice = random.choice(choices)
                    if user_choice == computer_choice:
                        result = "It's a tie!"
                    else:
                        result = results.get(
                            (user_choice, computer_choice), "Computer wins!"
                        )

    pygame.display.flip()
