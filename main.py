import sys
import pygame

WIDTH, HEIGHT = 800, 600
FPS = 60
PLAYER_SPEED = 300  # pixels per second


class RectSprite(pygame.sprite.Sprite):
	def __init__(self, color, x, y, w, h):
		super().__init__()
		self.image = pygame.Surface((w, h))
		self.image.fill(color)
		self.rect = self.image.get_rect(topleft=(x, y))


class Player(RectSprite):
	def update(self, keys, dt):
		dx = dy = 0
		speed = PLAYER_SPEED * dt
		if keys[pygame.K_LEFT] or keys[pygame.K_a]:
			dx -= speed
		if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
			dx += speed
		if keys[pygame.K_UP] or keys[pygame.K_w]:
			dy -= speed
		if keys[pygame.K_DOWN] or keys[pygame.K_s]:
			dy += speed

		# Apply movement and clamp to screen
		self.rect.x += int(dx)
		self.rect.y += int(dy)
		if self.rect.left < 0:
			self.rect.left = 0
		if self.rect.top < 0:
			self.rect.top = 0
		if self.rect.right > WIDTH:
			self.rect.right = WIDTH
		if self.rect.bottom > HEIGHT:
			self.rect.bottom = HEIGHT


def main():
	pygame.init()
	screen = pygame.display.set_mode((WIDTH, HEIGHT))
	pygame.display.set_caption("Two Rectangular Sprites - Pygame")
	clock = pygame.time.Clock()

	# Create sprites: a player (controlled) and another rectangular sprite
	player = Player((70, 130, 180), 50, HEIGHT // 2 - 25, 50, 50)
	other = RectSprite((200, 50, 50), WIDTH - 150, HEIGHT // 2 - 40, 80, 80)

	all_sprites = pygame.sprite.Group()
	all_sprites.add(player)
	all_sprites.add(other)

	running = True
	while running:
		dt = clock.tick(FPS) / 1000.0
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				running = False
			elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
				running = False

		keys = pygame.key.get_pressed()
		player.update(keys, dt)

		screen.fill((30, 30, 30))
		all_sprites.draw(screen)
		pygame.display.flip()

	pygame.quit()
	sys.exit()


if __name__ == "__main__":
	main()

