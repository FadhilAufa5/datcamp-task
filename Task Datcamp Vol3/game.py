import pygame
import time
import random

# Inisialisasi pygame
pygame.init()

# Warna
putih = (255, 255, 255)
hitam = (0, 0, 0)
merah = (255, 0, 0)
hijau = (0, 255, 0)

# Ukuran layar
lebar = 600
tinggi = 400
layar = pygame.display.set_mode((lebar, tinggi))
pygame.display.set_caption('🐍 Game Ular by ChatGPT')

# Kecepatan
clock = pygame.time.Clock()
kecepatan = 15

# Ukuran blok ular
ukuran_blok = 20
font = pygame.font.SysFont(None, 35)

def skor(skor):
    value = font.render(f"Skor: {skor}", True, hitam)
    layar.blit(value, [0, 0])

def gambar_ular(ukuran_blok, daftar_ular):
    for x in daftar_ular:
        pygame.draw.rect(layar, hijau, [x[0], x[1], ukuran_blok, ukuran_blok])

def game_loop():
    game_over = False
    game_close = False

    x1 = lebar / 2
    y1 = tinggi / 2

    x1_pergerakan = 0
    y1_pergerakan = 0

    daftar_ular = []
    panjang_ular = 1

    makanan_x = round(random.randrange(0, lebar - ukuran_blok) / 20.0) * 20.0
    makanan_y = round(random.randrange(0, tinggi - ukuran_blok) / 20.0) * 20.0

    while not game_over:

        while game_close:
            layar.fill(putih)
            pesan = font.render("Game Over! Tekan Q untuk keluar atau C untuk main lagi", True, merah)
            layar.blit(pesan, [lebar / 6, tinggi / 3])
            skor(panjang_ular - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game_loop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x1_pergerakan = -ukuran_blok
                    y1_pergerakan = 0
                elif event.key == pygame.K_RIGHT:
                    x1_pergerakan = ukuran_blok
                    y1_pergerakan = 0
                elif event.key == pygame.K_UP:
                    y1_pergerakan = -ukuran_blok
                    x1_pergerakan = 0
                elif event.key == pygame.K_DOWN:
                    y1_pergerakan = ukuran_blok
                    x1_pergerakan = 0

        x1 += x1_pergerakan
        y1 += y1_pergerakan

        if x1 >= lebar or x1 < 0 or y1 >= tinggi or y1 < 0:
            game_close = True

        layar.fill(putih)
        pygame.draw.rect(layar, merah, [makanan_x, makanan_y, ukuran_blok, ukuran_blok])
        kepala = []
        kepala.append(x1)
        kepala.append(y1)
        daftar_ular.append(kepala)

        if len(daftar_ular) > panjang_ular:
            del daftar_ular[0]

        for blok in daftar_ular[:-1]:
            if blok == kepala:
                game_close = True

        gambar_ular(ukuran_blok, daftar_ular)
        skor(panjang_ular - 1)

        pygame.display.update()

        if x1 == makanan_x and y1 == makanan_y:
            makanan_x = round(random.randrange(0, lebar - ukuran_blok) / 20.0) * 20.0
            makanan_y = round(random.randrange(0, tinggi - ukuran_blok) / 20.0) * 20.0
            panjang_ular += 1

        clock.tick(kecepatan)

    pygame.quit()
    quit()

# Mulai game
game_loop()
