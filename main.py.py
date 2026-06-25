import os
import sys
import random
import pygame

# --- ⚙️ गेम स्क्रीन सेटअप ---
pygame.init()
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 700
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Flappy Bird: Family Edition - Developed by Aadi")
clock = pygame.time.Clock()

# --- 📁 आपका फोल्डर और इमेजेस का रास्ता ---
current_dir = os.path.dirname(os.path.abspath(__file__))

# 🏙️ 1. बैकग्राउंड इमेज लोड करना (विंडोज के दोनों एक्सटेंशन चेक करेगा)
try:
    bg_path = os.path.join(current_dir, "background.png")
    bg_image = pygame.image.load(bg_path).convert()
except Exception:
    try:
        bg_path = os.path.join(current_dir, "background.png.png")
        bg_image = pygame.image.load(bg_path).convert()
    except Exception:
        # अगर कोई इमेज न मिले तो बैकअप के लिए स्काई ब्लू स्क्रीन
        bg_image = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        bg_image.fill((100, 149, 237))

bg_image = pygame.transform.scale(bg_image, (SCREEN_WIDTH, SCREEN_HEIGHT))

# 📸 2. आपकी फोटो लोड करने का फंक्शन (विंडोज के एक्सटेंशन के हिसाब से)
def load_family_photo(file_name, backup_color):
    path = os.path.join(current_dir, file_name)
    try:
        img = pygame.image.load(path).convert_alpha()
        return pygame.transform.scale(img, (50, 50))
    except Exception:
        try:
            # .png.png वाला चेक
            img = pygame.image.load(path + ".png").convert_alpha()
            return pygame.transform.scale(img, (50, 50))
        except Exception:
            # अगर फोटो न मिले तो बैकअप पीला गोला
            surf = pygame.Surface((50, 50), pygame.SRCALPHA)
            pygame.draw.circle(surf, backup_color, (25, 25), 22)
            return surf

img_aap = load_family_photo('photo_aapki.png', (255, 215, 0))
import os

# पोल की इमेज लोड करें और उसे गेम के रेक्टेंगल साइज में बदलें
# (नीचे 80, 500 की जगह अपने पोल की चौड़ाई और लंबाई लिख सकते हैं)
pole_img_original = pygame.image.load('pole.png').convert_alpha()
pole_image = pygame.transform.scale(pole_img_original, (300,400))

# ऊपर वाले पोल के लिए इमेज को उल्टा (Flip) करें ताकि वह ऊपर से लटकता हुआ दिखे
pole_image_top = pygame.transform.flip(pole_image, False, True)

# मोदी जी की फनी साउंड लोड करने के लिए
game_over_sound = pygame.mixer.Sound('modi.mp3')


# --- 🏃 प्लेयर क्लास ---
class FamilyPlayer:
    def __init__(self, x, y, image, label):
        self.x = x
        self.y = y
        self.image = image
        self.label = label
        self.movement = 0
        self.is_alive = True
           
    def jump(self):
        if self.is_alive:
            self.movement = JUMP_STRENGTH

    def update(self):
        if not self.is_alive:
            return
        # ग्रेविटी (नीचे गिरना)
        self.movement += GRAVITY
        self.y += self.movement
            
        # जमीन या आसमान से टकराने का चेक
        if self.y <= 0 or self.y >= SCREEN_HEIGHT - 50:
            self.is_alive = False

    def draw(self):
        if self.is_alive:
            screen.blit(self.image, (int(self.x), int(self.y)))

    def get_rect(self):
        return pygame.Rect(self.x, self.y, 50, 50)
    
        


# --- 🎨 कलर्स और सेटिंग्स ---
WHITE = (255, 255, 255)
RED = (255, 50, 50)
PIPE_GREEN = (34, 139, 34)

GRAVITY = 0.25
JUMP_STRENGTH = -6
PIPE_WIDTH = 150
PIPE_GAP = 300         
PIPE_SPEED = 3

# --- ऑब्जेक्ट्स बनाना ---
players = [
    FamilyPlayer(80, 350, img_aap, "AADI JI")
]

pipe_x = SCREEN_WIDTH
pipe_height = random.randint(180, 250)
score = 0
for p in players: p.is_alive = True
pygame.font.init()
font = pygame.font.SysFont('Arial', 24)

sound_played = False

# ========================================================
# 🔄 असली और फ्रेश MAIN GAME LOOP
# ========================================================
while True:
    # --- स्टेप 1: कीबोर्ड इनपुट ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                game_started = True  # यह लाइन यहाँ डाल दो
            if event.key == pygame.K_r:
                # ... आपका पुराना रीस्टार्ट कोड ...
                sound_played = False
                game_started = True  # रीस्टार्ट होते ही गेम शुरू मानी जाएगी

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                for p in players:
                    p.jump() # स्पेस दबाने पर आपकी फोटो उड़ेगी
            
            if event.key == pygame.K_r: # 'R' दबाने पर रीस्टार्ट
                pipe_x = SCREEN_WIDTH
                pipe_height = random.randint(150, 450)
                score = 0
                for p in players:
                    p.y = 350
                    p.movement = 0
                    p.is_alive = True
                sound_played = False
                game_started = False
    # खंभों (Pipes) के बक्से बनाना
    top_pipe_rect = pygame.Rect(pipe_x, 0, PIPE_WIDTH, pipe_height)
    bottom_pipe_rect = pygame.Rect(pipe_x, pipe_height + PIPE_GAP, PIPE_WIDTH, SCREEN_HEIGHT)

    # खंभों को आगे बढ़ाना
    any_player_alive = any(p.is_alive for p in players)
    if any_player_alive:
        pipe_x -= PIPE_SPEED
        if pipe_x < -PIPE_WIDTH:
            pipe_x = SCREEN_WIDTH
            pipe_height = random.randint(220, 450)
            score += 1

    # --- स्टेप 2: फिजिक्स और कोलिजन चेक ---
    for p in players:
        if p.is_alive:
            p.update()
            # खंभों से टकराने पर आउट होना
            if p.get_rect().colliderect(top_pipe_rect) or p.get_rect().colliderect(bottom_pipe_rect):
                p.is_alive = False

    # --- स्टेप 3: DRAWING SECTION (बिल्कुल सही क्रम में) ---
    # 1. सबसे पहले आपका शानदार माउंटेन बैकग्राउंड छपेगा
    screen.blit(bg_image, (0, 0))

    # 2. उसके ऊपर हरे खंभे (Pipes) चलेंगे
    # हरे खंभों की जगह आपका नया शानदार पोल छपेगा
    screen.blit(pole_image_top, (top_pipe_rect.x, top_pipe_rect.y))
    screen.blit(pole_image, (bottom_pipe_rect.x, bottom_pipe_rect.y))

    # 3. सबसे ऊपर आपकी फोटो (या बैकअप गोला) उड़ेगी
    for p in players:
        p.draw()

    # 4. स्कोर बोर्ड दिखाना
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (20, 20))    
    status_y = 60
    screen.blit(font.render("Family Leaderboard:", True, WHITE), (20, status_y))
    for i, p in enumerate(players):
        status_str = "Flying" if p.is_alive else "Out ❌"
        txt_color = WHITE if p.is_alive else RED
        lbl = font.render(f"{p.label}: {status_str}", True, txt_color)
        screen.blit(lbl, (20, status_y + 30 + (i * 25)))

    if not sound_played:
        game_over_sound.play()
        sound_played = True
        if not any_player_alive:
        # अगर स्कोर 0 से ज़्यादा है (यानी गेम सच में खेली गई है), केवल तभी आवाज़ आएगी
         if not sound_played and score > 0:
            game_over_sound.play()
    
        over_text = font.render("CHAL NIKAL", True, PIPE_GREEN)
        restart_text = font.render("Press 'R' to Restart", True, WHITE)
        screen.blit(over_text, (SCREEN_WIDTH // 2 - 80, SCREEN_HEIGHT // 2 - 20))
        screen.blit(restart_text, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 + 20))

    # स्क्रीन अपडेट और फ्रेम रेट
    pygame.display.flip()
    clock.tick(60)
