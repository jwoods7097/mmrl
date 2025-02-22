import pygame

# Define events
UPDATE = pygame.USEREVENT + 1

def invoke(event):
    pygame.event.post(pygame.event.Event(event))
