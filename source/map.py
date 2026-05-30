import pygame
import pytmx
from setting import *

class tiledmap:
    def __init__(self,filename):
        self.tmx_data=pytmx.load_pygame(filename,pixelalpha=True)
        self.width= self.tmx_data.width*self.tmx_data.tilewidth
        self.height= self.tmx_data.height*self.tmx_data.tileheight
        self.walls= pygame.sprite.Group()
        self.gai = pygame.sprite.Group()
        self.gach_dau = pygame.sprite.Group()
        self.gach_mat = pygame.sprite.Group()
        self.cot_co = pygame.sprite.Group()
        self.load_walls()

    def load_walls(self):
        for layer in self.tmx_data.visible_layers:
            if isinstance(layer,pytmx.TiledTileLayer):
                if layer.name == "gach":
                    for x,y,gid in layer:
                        tile_image=self.tmx_data.get_tile_image_by_gid(gid)
                        if tile_image:
                            wall_sprite = pygame.sprite.Sprite()
                            wall_sprite.rect = pygame.Rect(
                                x*self.tmx_data.tilewidth,
                                y*self.tmx_data.tileheight,
                                self.tmx_data.tilewidth,
                                self.tmx_data.tileheight
                            )
                            self.walls.add(wall_sprite)
                elif layer.name == "gai":
                    for x,y,gid in layer:
                        tile_image=self.tmx_data.get_tile_image_by_gid(gid)
                        if tile_image:
                            gai_sprite = pygame.sprite.Sprite()
                            gai_sprite.image = tile_image
                            gai_sprite.target_y = y * self.tmx_data.tileheight
                            gai_sprite.start_y = gai_sprite.target_y + self.tmx_data.tileheight
                            gai_sprite.rect = pygame.Rect(
                                x*self.tmx_data.tilewidth,
                                gai_sprite.start_y,
                                self.tmx_data.tilewidth,
                                self.tmx_data.tileheight
                            )
                            gai_sprite.is_active = False
                            self.gai.add(gai_sprite)
                elif layer.name == "gach_dau":
                    for x,y,gid in layer:
                        tile_image=self.tmx_data.get_tile_image_by_gid(gid)
                        if tile_image:
                            block_sprite = pygame.sprite.Sprite()
                            block_sprite.image = tile_image
                            block_sprite.rect = pygame.Rect(
                                x*self.tmx_data.tilewidth,
                                y*self.tmx_data.tileheight,
                                self.tmx_data.tilewidth,
                                self.tmx_data.tileheight
                            )
                            block_sprite.is_revealed = False
                            self.gach_dau.add(block_sprite)

                elif layer.name == "gach_mat":
                    for x,y,gid in layer:
                        tile_image=self.tmx_data.get_tile_image_by_gid(gid)
                        if tile_image:
                            fake_sprite = pygame.sprite.Sprite()
                            fake_sprite.image = tile_image
                            fake_sprite.rect = pygame.Rect(
                                x*self.tmx_data.tilewidth,
                                y*self.tmx_data.tileheight,
                                self.tmx_data.tilewidth,
                                self.tmx_data.tileheight)
                            fake_sprite.is_broken = False
                            self.gach_mat.add(fake_sprite)
                elif layer.name == "cot_co":
                    for x,y,gid in layer:
                        tile_image=self.tmx_data.get_tile_image_by_gid(gid)
                        if tile_image:
                            co_sprite = pygame.sprite.Sprite()
                            co_sprite.image = tile_image
                            co_sprite.rect = pygame.Rect(
                                x*self.tmx_data.tilewidth,
                                y*self.tmx_data.tileheight,
                                self.tmx_data.tilewidth,
                                self.tmx_data.tileheight)
                            self.cot_co.add(co_sprite)


    def draw(self,surface,camera):
        layer_phi_vat_ly=["background","may","than cay","la cay"]
        for name in layer_phi_vat_ly:
            for layer in self.tmx_data.visible_layers:
                if isinstance(layer,pytmx.TiledTileLayer) and layer.name == name:
                    for x,y,gid in layer:
                        tile_image=self.tmx_data.get_tile_image_by_gid(gid)
                        if tile_image:
                            tile_x=x*self.tmx_data.tilewidth
                            tile_y=y*self.tmx_data.tileheight
                            tile_rect=pygame.Rect(tile_x,tile_y,self.tmx_data.tilewidth,self.tmx_data.tileheight)
                            surface.blit(tile_image,camera.apply_rect(tile_rect))
        for gai in self.gai:
            if not gai.is_active:
                surface.blit(gai.image,camera.apply(gai))
        for layer in self.tmx_data.visible_layers:
            if isinstance(layer,pytmx.TiledTileLayer) and layer.name == "gach":
                for x,y,gid in layer:
                    tile_image=self.tmx_data.get_tile_image_by_gid(gid)
                    if tile_image:
                        tile_x=x*self.tmx_data.tilewidth
                        tile_y=y*self.tmx_data.tileheight
                        tile_rect=pygame.Rect(tile_x,tile_y,self.tmx_data.tilewidth,self.tmx_data.tileheight)
                        surface.blit(tile_image,camera.apply_rect(tile_rect))
        for block in self.gach_mat:
            if not block.is_broken:
                surface.blit(block.image,camera.apply(block))

        for gai in self.gai:
            if gai.is_active:
                surface.blit(gai.image,camera.apply(gai))

        for block in self.gach_dau:
            if block.is_revealed:
                surface.blit(block.image,camera.apply(block))
        for flag in self.cot_co:
            surface.blit(flag.image,camera.apply(flag))