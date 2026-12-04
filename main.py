# Pioneer Clicker, Step 5: Prices That Grow (the Finished Game)
# Replace EVERYTHING in main.py with this whole program.
# Lines ending in NEW or CHANGED are different from Step 4.

import os
import pygame

# === SETUP ===
# Make Python look for files (images, sounds, music) in the SAME folder as this .py file.
# Without this line, you can get "FileNotFoundError: No file 'pete.png' found"
# when VS Code runs your game from a different folder.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()                                  # Start PyGame so we can use it
screen = pygame.display.set_mode((600, 700))   # Create a 600 by 700 pixel window
pygame.display.set_caption("Punch the Boxer")  # Text shown in the window's title bar
font = pygame.font.Font(None, 48)              # Default font, size 48
clock = pygame.time.Clock()                    # Controls how fast the loop runs

# Load Pete's picture and the Store logo (the upgrade button).
# Pete's file is 535 x 466 pixels, too big for the window, so we shrink it.
click_img = pygame.image.load("boxer.png")
logo_img = pygame.image.load("Store.png")
click_img = pygame.transform.scale(click_img, (300, 261))

# A "rect" is a rectangle that holds the position and size of an image.
# We use rects to know where to draw images and to detect mouse clicks.
click_rect = click_img.get_rect(topleft=(150, 70))    # Boxer sits below the banner
logo_rect = logo_img.get_rect(topleft=(180, 540))     # Logo sits below the text

# === GAME VARIABLES ===
score = 0     # How many points the player has earned
ppc = 5       # Points Per Click, how much each click is worth
cost = 500    # How much the next upgrade costs

# Load and play music
pygame.mixer.music.load("music.mp3")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

punch_sound = pygame.mixer.Sound("punch.wav")
ouch_sound = pygame.mixer.Sound("ouch.wav")
OUCH_EVENT = pygame.USEREVENT + 1

# === MAIN GAME LOOP ===
# This loop runs over and over until the player closes the window.
# Each pass through the loop is called a "frame".
running = True
while running:

    # --- Handle events (clicks, keys, closing the window) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False                  # Player clicked the X to close the window

        if event.type == pygame.MOUSEBUTTONDOWN:
            # Did the player click on Pete?
            # collidepoint checks if the mouse position is inside the rect.
            if click_rect.collidepoint(event.pos):
                score = score + ppc          # Reward the player with ppc points
                punch_sound.play()

            # Did the player click on the logo AND have enough score to afford it?
            if logo_rect.collidepoint(event.pos) and score >= cost:
                score = score - cost         # Pay the cost
                ppc = ppc + 1                # Each click is now worth one more point
                cost = int(cost * 1.5)       # NEW: next upgrade costs 50 percent more

    # --- Draw everything to the screen ---
    # Always fill the background first, otherwise old frames stay visible.
    # Draw a simple generic boxing-ring background.
    screen.fill((210, 220, 230))
    pygame.draw.rect(screen, (90, 70, 50), (0, 600, 600, 100))
    pygame.draw.rect(screen, (255, 255, 255), (40, 330, 520, 270))

    # Draw a red banner across the top.
    pygame.draw.rect(screen, (180, 20, 30), (0, 0, 600, 58))
    banner = font.render("Boxer Punch Level UP", True, (255, 255, 255))
    banner_rect = banner.get_rect(center=(300, 29))
    screen.blit(banner, banner_rect)

    # blit means "paste this image onto the screen at this position".
    screen.blit(click_img, click_rect)

    # font.render turns a string into a text image. Then we blit it onto the screen.
    # The True means "smooth the edges". (0, 0, 0) is black.
    screen.blit(font.render(f"Score: {score}", True, (0, 0, 0)), (200, 360))
    screen.blit(font.render(f"PPC: {ppc}", True, (0, 0, 0)), (200, 410))
    screen.blit(font.render(f"Upgrade: {cost}", True, (0, 0, 0)), (200, 460))

    # Only show the logo (the upgrade button) when the player can afford it.
    if score >= cost:                                               # NEW
        screen.blit(logo_img, logo_rect)                            # CHANGED: indented

    # Tell PyGame to actually show everything we just drew this frame.
    pygame.display.flip()

    # Wait so the loop runs at most 60 frames per second.
    # Without this, the game runs as fast as your computer allows.
    clock.tick(60)

# When the loop ends, stop the music and shut PyGame down cleanly.
pygame.mixer.music.stop()
pygame.quit()

# ----- end of Step 5 -----