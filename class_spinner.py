import pygame
import sys
import random

pygame.init()

# --- Constants ---
WIDTH, HEIGHT = 800, 600
TILE_SIZE = 50
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 20, 60)
BLUE = (65, 105, 225)
LIGHT_GREEN = (144, 238, 144)
DARK_GREEN = (0, 70, 0)
GRAY = (150, 150, 150)
BROWN = (101, 67, 33)
DARK_GRAY = (80, 80, 80)
GOLD = (218, 165, 32)
YELLOW = (255, 255, 0)

# Classes and chances
classes = ["Warrior", "Mage", "Skeleton", "Archer", "Rogue"]
chances = [30, 25, 15, 20, 10]
total_spins = 5

# Map class to player color
class_colors = {
    "Warrior": RED,
    "Mage": BLUE,
    "Skeleton": DARK_GRAY,
    "Archer": DARK_GREEN,
    "Rogue": GOLD
}

# Class-specific starting skills
class_starting_skills = {
    "Warrior": "Slash",
    "Mage": "Fireball",
    "Skeleton": "Bone Throw",
    "Archer": "Arrow Shot",
    "Rogue": "Backstab"
}

# Skill descriptions
skill_descriptions = {
    "Slash": "Cuts a tree in front of you.",
    "Fireball": "Launch a fireball forward.",
    "Bone Throw": "Throw a bone at enemies.",
    "Arrow Shot": "Shoot an arrow forward.",
    "Backstab": "Deal extra damage from behind."
}

# Player starting stats
class_starting_stats = {
    "Warrior": {"HP": 100, "Attack": 15, "Defense": 10},
    "Mage": {"HP": 80, "Attack": 20, "Defense": 5},
    "Skeleton": {"HP": 70, "Attack": 10, "Defense": 5},
    "Archer": {"HP": 90, "Attack": 12, "Defense": 8},
    "Rogue": {"HP": 85, "Attack": 14, "Defense": 6}
}

# Skill colors for visual attacks
skill_colors = {
    "Slash": RED,
    "Fireball": BLUE,
    "Arrow Shot": GOLD,
    "Backstab": YELLOW,
    "Bone Throw": DARK_GRAY
}

# Pygame setup
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Medieval RPG")
clock = pygame.time.Clock()

# Fonts
font = pygame.font.SysFont(None, 60)
small_font = pygame.font.SysFont(None, 30)
title_font = pygame.font.SysFont("Times New Roman", 80, bold=True)
subtitle_font = pygame.font.SysFont("Times New Roman", 40)

# Spinner buttons
button_rect = pygame.Rect(WIDTH//2 - 100, HEIGHT//2, 200, 60)
finish_rect = pygame.Rect(WIDTH//2 - 100, HEIGHT//2 + 100, 200, 60)

# --- Draw attack rectangle ---
def draw_attack(screen, player_pos, skill_name, direction):
    color = skill_colors.get(skill_name, RED)
    attack_length = TILE_SIZE
    attack_rect = pygame.Rect(
        player_pos[0] + direction[0]*attack_length,
        player_pos[1] + direction[1]*attack_length,
        TILE_SIZE, TILE_SIZE
    )
    pygame.draw.rect(screen, color, attack_rect)

# --- Title Screen ---
def title_screen():
    running = True
    fade_out = False
    alpha = 255
    title_surface = pygame.Surface((WIDTH, HEIGHT))
    title_surface.fill(BLACK)

    while running:
        screen.fill(BLACK)
        screen.blit(title_font.render("Medieval RPG", True, GOLD), (WIDTH//2 - 200, HEIGHT//3))
        screen.blit(subtitle_font.render("Press Enter to Start", True, WHITE), (WIDTH//2 - 150, HEIGHT//2))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                fade_out = True

        if fade_out:
            alpha -= 10
            if alpha <= 0:
                running = False
            else:
                title_surface.set_alpha(alpha)
                screen.blit(title_surface, (0, 0))

        pygame.display.flip()
        clock.tick(60)

# --- Class Spinner ---
def class_spinner():
    selected_class = ""
    no_spin_message_timer = 0
    remaining_spins_local = total_spins
    running = True

    while running:
        screen.fill(WHITE)
        pygame.draw.rect(screen, BLUE, button_rect)
        screen.blit(font.render("SPIN!", True, WHITE), (button_rect.x + 40, button_rect.y + 10))
        pygame.draw.rect(screen, DARK_GREEN, finish_rect)
        screen.blit(font.render("FINISH", True, WHITE), (finish_rect.x + 20, finish_rect.y + 10))

        if selected_class:
            screen.blit(font.render(f"Class: {selected_class}", True, class_colors[selected_class]), (WIDTH//2 - 150, HEIGHT//2 - 150))
        screen.blit(small_font.render(f"Remaining Spins: {remaining_spins_local}", True, BLACK), (WIDTH//2 - 90, HEIGHT - 80))

        for i, (cls, chance) in enumerate(zip(classes, chances)):
            screen.blit(small_font.render(f"{cls}: {chance}%", True, BLACK), (20, HEIGHT - 150 + i*30))

        if no_spin_message_timer > 0:
            screen.blit(small_font.render("No Spins Left!", True, RED), (WIDTH//2 - 80, HEIGHT//2 + 50))
            no_spin_message_timer -= 1

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_rect.collidepoint(event.pos):
                    if remaining_spins_local > 0:
                        selected_class = random.choices(classes, weights=chances, k=1)[0]
                        remaining_spins_local -= 1
                    else:
                        no_spin_message_timer = 60
                if finish_rect.collidepoint(event.pos) and selected_class:
                    top_down_map(selected_class)
                    running = False

        pygame.display.flip()
        clock.tick(60)

# --- Inventory Screen ---
def inventory_screen(selected_class, skills, stats):
    running = True
    while running:
        screen.fill(GRAY)
        mouse_pos = pygame.mouse.get_pos()

        # Draw stats on left
        stats_x = 50
        stats_y = 50
        screen.blit(title_font.render("Stats", True, WHITE), (stats_x, stats_y))
        offset = 60
        for stat_name, value in stats.items():
            screen.blit(small_font.render(f"{stat_name}: {value}", True, WHITE), (stats_x, stats_y + offset))
            offset += 30

        # Draw hotbar/skills on right
        hotbar_x = WIDTH - 300
        hotbar_y = 50
        screen.blit(title_font.render("Skills", True, WHITE), (hotbar_x, hotbar_y))
        for i, skill in enumerate(skills):
            rect = pygame.Rect(hotbar_x, hotbar_y + 70 + i*60, 200, 50)
            pygame.draw.rect(screen, WHITE, rect)
            text = small_font.render(skill if skill else "Empty", True, BLACK)
            screen.blit(text, (rect.x + 10, rect.y + 10))
            key_text = small_font.render(str(i+1), True, BLACK)
            screen.blit(key_text, (rect.x + 170, rect.y + 10))
            if rect.collidepoint(mouse_pos) and skill:
                desc_text = small_font.render(skill_descriptions.get(skill, "No description"), True, YELLOW)
                screen.blit(desc_text, (rect.x + 220, rect.y + 10))

        screen.blit(small_font.render("Press I to close inventory", True, WHITE), (WIDTH//2 - 100, HEIGHT - 50))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_i:
                running = False

        pygame.display.flip()
        clock.tick(30)

# --- Top-Down Map with Villages, NPCs, and Clear Roads ---
def top_down_map(selected_class):
    player_tx, player_ty = 0, 0
    player_color = class_colors.get(selected_class, RED)
    tiles = {}

    # Hotbar
    skills = [class_starting_skills[selected_class], "", "", "", ""]
    selected_skill = 0
    stats = class_starting_stats[selected_class]
    last_move = (0, -1)

    # Spawn clearing
    clearing_radius = 3
    for dx in range(-clearing_radius, clearing_radius+1):
        for dy in range(-clearing_radius, clearing_radius+1):
            tiles[(player_tx+dx, player_ty+dy)] = 'grass'

    # Village generation with roads
    village_coords = []
    for _ in range(2):
        while True:
            vx = random.randint(-20, 20)
            vy = random.randint(-15, 15)
            w, h = 12, 12
            clear = all(tiles.get((vx+dx, vy+dy), 'grass')=='grass' for dx in range(w) for dy in range(h))
            if clear:
                # Houses 3x3 in columns with 1-tile roads in between
                for i in range(0, w, 4):
                    for j in range(0, h, 4):
                        for dx in range(3):
                            for dy in range(3):
                                tiles[(vx+i+dx, vy+j+dy)] = 'village'
                        # 1-tile road remains grass between columns
                        for r in range(3):
                            tiles[(vx+i+3, vy+j+r)] = 'grass'
                village_coords.append((vx, vy, w, h))
                break

    # NPCs with names
    npc_names = ["Eldon","Marla","Finn","Rina","Garrick","Lina","Doran"]
    npcs = []
    for vx, vy, w, h in village_coords:
        for _ in range(random.randint(3,5)):
            npc_x = vx + random.randint(0,w-1)
            npc_y = vy + random.randint(0,h-1)
            if tiles.get((npc_x,npc_y))=='village':
                npcs.append({"x":npc_x,"y":npc_y,"dir":random.choice([(1,0),(-1,0),(0,1),(0,-1)]),
                             "name": random.choice(npc_names)})

    # Tile generation for unexplored areas
    def generate_tile(tx, ty):
        if (tx, ty) in tiles:
            return
        rand = random.randint(1,10)
        if rand==1: tiles[(tx, ty)]='tree'
        elif rand==2: tiles[(tx, ty)]='boulder'
        else: tiles[(tx, ty)]='grass'

    running = True
    while running:
        screen.fill(GRAY)
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if pygame.K_1 <= event.key <= pygame.K_5:
                    selected_skill = event.key - pygame.K_1
                if event.key == pygame.K_i: inventory_screen(selected_class, skills, stats)
                if event.key == pygame.K_1 and skills[0]:
                    target_tile = (player_tx + last_move[0], player_ty + last_move[1])
                    if tiles.get(target_tile) == 'tree': tiles[target_tile]='grass'
                    draw_attack(screen,(10*TILE_SIZE,8*TILE_SIZE),skills[0],last_move)

        # Player movement
        keys = pygame.key.get_pressed()
        move_x, move_y = 0, 0
        if keys[pygame.K_w] or keys[pygame.K_UP]: move_y=-1
        elif keys[pygame.K_s] or keys[pygame.K_DOWN]: move_y=1
        if keys[pygame.K_a] or keys[pygame.K_LEFT]: move_x=-1
        elif keys[pygame.K_d] or keys[pygame.K_RIGHT]: move_x=1
        if move_x!=0 or move_y!=0: last_move=(move_x,move_y)
        target_tile=(player_tx+move_x,player_ty+move_y)
        if target_tile not in tiles: generate_tile(*target_tile)
        if tiles.get(target_tile,'grass') not in ['tree','boulder','village']: player_tx+=move_x; player_ty+=move_y

        # NPC movement (stay inside village)
        for npc in npcs:
            if random.random()<0.2: npc["dir"]=random.choice([(1,0),(-1,0),(0,1),(0,-1)])
            next_pos = (npc["x"]+npc["dir"][0], npc["y"]+npc["dir"][1])
            if tiles.get(next_pos)=='village': npc["x"],npc["y"]=next_pos

        # Draw tiles
        for i in range(-10,11):
            for j in range(-8,9):
                tx, ty = player_tx+i, player_ty+j
                if (tx, ty) not in tiles: generate_tile(tx,ty)
                t_type = tiles[(tx,ty)]
                color = LIGHT_GREEN if t_type=='grass' else BROWN if t_type=='tree' else DARK_GRAY if t_type=='boulder' else GOLD
                screen_x = (i+10)*TILE_SIZE
                screen_y = (j+8)*TILE_SIZE
                pygame.draw.rect(screen,color,(screen_x,screen_y,TILE_SIZE,TILE_SIZE))

        # Draw NPCs with names
        for npc in npcs:
            screen_x = (npc["x"]-player_tx+10)*TILE_SIZE
            screen_y = (npc["y"]-player_ty+8)*TILE_SIZE
            pygame.draw.rect(screen,(0,0,255),(screen_x,screen_y,TILE_SIZE,TILE_SIZE))
            screen.blit(small_font.render(npc["name"],True,BLACK),(screen_x,screen_y-15))

        # Draw player
        pygame.draw.rect(screen, player_color, (10*TILE_SIZE,8*TILE_SIZE,TILE_SIZE,TILE_SIZE))

        # Draw hotbar
        hotbar_width = TILE_SIZE*5+20
        hotbar_x = WIDTH//2 - hotbar_width//2
        hotbar_y = HEIGHT-70
        for i, skill in enumerate(skills):
            rect = pygame.Rect(hotbar_x+i*(TILE_SIZE+5), hotbar_y, TILE_SIZE, TILE_SIZE)
            pygame.draw.rect(screen, WHITE, rect)
            if i==selected_skill: pygame.draw.rect(screen, YELLOW, rect,3)
            if skill:
                text = small_font.render(skill[0],True,BLACK)
                screen.blit(text,(rect.x+TILE_SIZE//2-text.get_width()//2, rect.y+TILE_SIZE//2-text.get_height()//2))
            key_text = small_font.render(str(i+1), True, BLACK)
            screen.blit(key_text, (rect.x + TILE_SIZE - 15, rect.y + TILE_SIZE - 20))

        screen.blit(small_font.render(f"Class: {selected_class}",True,BLACK),(10,10))
        screen.blit(small_font.render(f"Skill: {skills[selected_skill] if skills[selected_skill] else 'Empty'}",True,BLACK),(WIDTH//2-50, HEIGHT-100))

        pygame.display.flip()
        clock.tick(10)

# --- Run Game ---
title_screen()
class_spinner()
