import pygame
from ui_manager import Button
from constants import COLOR_BG, COLOR_WHITE, FONT_PATH

class Shop:
    def __init__(self, roxy, font):
        self.roxy = roxy
        self.font = font
        self.active = False
        self.items = [
            {"name": "Batería Extra", "price": 20, "effect": ("recharge", 25)},
            {"name": "Kit de Mantenimiento", "price": 30, "effect": ("maintenance", 40)},
            {"name": "Juguete Nuevo", "price": 15, "effect": ("morale", 30)},
        ]
        self.buttons = []
        self.create_buttons()

    def create_buttons(self):
        self.buttons.clear()
        start_y = 150
        for i, item in enumerate(self.items):
            y = start_y + i * 60
            button_text = f"{item['name']} - {item['price']} monedas"
            btn = Button(150, y, 500, 50, button_text, self.font)
            self.buttons.append(btn)

    def toggle(self):
        self.active = not self.active

    def handle_click(self, mouse_pos):
        if not self.active:
            return

        for i, button in enumerate(self.buttons):
            if button.rect.collidepoint(mouse_pos):
                self.buy_item(i)

    def buy_item(self, item_index):
        item = self.items[item_index]
        if self.roxy.coins >= item["price"]:
            self.roxy.coins -= item["price"]
            stat, value = item["effect"]
            if hasattr(self.roxy, stat):
                current_value = getattr(self.roxy, stat)
                setattr(self.roxy, stat, min(100, current_value + value))
            print(f"Comprado: {item['name']}")
        else:
            print("Monedas insuficientes.")

    def draw(self, screen):
        if not self.active:
            return

        # Dibuja un fondo semi-transparente
        overlay = pygame.Surface((screen.get_width(), screen.get_height()), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))

        title_surf = self.font.render("Tienda", True, COLOR_WHITE)
        screen.blit(title_surf, (screen.get_width() // 2 - title_surf.get_width() // 2, 80))

        for button in self.buttons:
            button.draw(screen)