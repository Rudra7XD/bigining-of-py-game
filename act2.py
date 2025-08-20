import pygame

pygame.init()
screen_width , screen_height = 400, 500
display_surface = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("SAI      TAMA")

background_image = pygame.transform.scale(
    pygame.image.load("83125.png").convert(),
    (screen_width, screen_height)
)

onePUNCH_man = pygame.transform.scale(
    pygame.image.load("83125.png").convert_alpha(),(300,500)
)
onePUNCH_man_rect = onePUNCH_man.get_rect(center=(screen_width // 2, screen_height // 2))

text_font = pygame.font.Font(None, 36).render("SAI TAMA", True, pygame.Color("yellow"))

text_rect = text_font.get_rect(center=(screen_width // 2, screen_height - 2 + 110))

def game_loop():
    clock = pygame.time.Clock() 
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        #display_surface.blit = (background_image,(0,0)) 
        #display_surface.blit = (onePUNCH_man, onePUNCH_man_rect)

        pygame.display.flip() 
        clock.tick(20)

    pygame.quit()   

if __name__ == "__main__":
    game_loop()


             
