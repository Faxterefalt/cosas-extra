import pygame
import sys
import time

pygame.init()

ANCHO = 1000
ALTO = 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Torres de Hanoi - 5 Discos")

BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
MARRON = (139, 69, 19)
GRIS = (128, 128, 128)
AZUL_CLARO = (173, 216, 230)
VERDE_CLARO = (144, 238, 144)
AMARILLO_CLARO = (255, 255, 224)

COLORES_DISCOS = [
    (0, 255, 0),    # Verde (más pequeño - disco 1)
    (255, 165, 0),  # Naranja (disco 2)
    (128, 0, 128),  # Lila (disco 3)
    (0, 0, 255),    # Azul (disco 4)
    (255, 0, 0)     # Rojo (más grande - disco 5)
]

NOMBRES_COLORES = ["Verde", "Naranja", "Lila", "Azul", "Rojo"]

NUM_DISCOS = 5
TORRE_ANCHO = 8
TORRE_ALTO = 300
BASE_ANCHO = 200
BASE_ALTO = 20

TORRES_X = [200, 500, 800]
TORRE_Y = 400

class TorresHanoi:
    def __init__(self):
        self.torres = [list(range(NUM_DISCOS, 0, -1)), [], []]
        self.movimientos = []
        self.solucion = []
        self.animando = False
        self.mostrar_pasos = False
        self.scroll_y = 0
        
    def resolver(self, n, origen, destino, auxiliar):
        """Algoritmo recursivo para resolver las Torres de Hanoi"""
        if n == 1:
            self.solucion.append((origen, destino))
        else:
            self.resolver(n-1, origen, auxiliar, destino)
            self.solucion.append((origen, destino))
            self.resolver(n-1, auxiliar, destino, origen)
    
    def mover_disco(self, origen, destino):
        """Mueve un disco de una torre a otra"""
        if self.torres[origen]:
            disco = self.torres[origen].pop()
            self.torres[destino].append(disco)
            return disco
        return None
    
    def obtener_nombre_disco(self, numero_disco):
        """Obtiene el nombre del color del disco según el orden correcto"""
        nombres = ["", "Verde", "Naranja", "Lila", "Azul", "Rojo"]
        return nombres[numero_disco]
    
    def dibujar_torre(self, pantalla, x, y, discos):
        """Dibuja una torre con sus discos"""
        base_rect = pygame.Rect(x - BASE_ANCHO//2, y, BASE_ANCHO, BASE_ALTO)
        pygame.draw.rect(pantalla, MARRON, base_rect)
        
        poste_rect = pygame.Rect(x - TORRE_ANCHO//2, y - TORRE_ALTO, TORRE_ANCHO, TORRE_ALTO)
        pygame.draw.rect(pantalla, MARRON, poste_rect)
        
        for i, disco in enumerate(discos):
            disco_ancho = 40 + (disco - 1) * 25
            disco_alto = 25
            disco_x = x - disco_ancho // 2
            disco_y = y - BASE_ALTO - (i + 1) * disco_alto
            
            sombra_rect = pygame.Rect(disco_x + 3, disco_y + 3, disco_ancho, disco_alto)
            pygame.draw.rect(pantalla, GRIS, sombra_rect)
            pygame.draw.rect(pantalla, GRIS, sombra_rect, 2)
            
            disco_rect = pygame.Rect(disco_x, disco_y, disco_ancho, disco_alto)
            color = COLORES_DISCOS[disco - 1]  
            pygame.draw.rect(pantalla, color, disco_rect)
            pygame.draw.rect(pantalla, NEGRO, disco_rect, 2)
    
    def dibujar_pasos(self, pantalla):
        """Dibuja la pantalla con todos los pasos de la solución"""
        pantalla.fill(AZUL_CLARO)
        
        font_titulo = pygame.font.Font(None, 42)
        titulo = font_titulo.render("🏆 ¡PROBLEMA RESUELTO! 🏆", True, NEGRO)
        pantalla.blit(titulo, (ANCHO//2 - titulo.get_width()//2, 20))
        
        font_subtitulo = pygame.font.Font(None, 28)
        subtitulo = font_subtitulo.render(f"Solución completa en {len(self.solucion)} movimientos", True, NEGRO)
        pantalla.blit(subtitulo, (ANCHO//2 - subtitulo.get_width()//2, 70))
        
        # Leyenda de colores
        font_leyenda = pygame.font.Font(None, 20)
        leyenda_text = "Orden de tamaños: Verde (pequeño) → Naranja → Lila → Azul → Rojo (grande)"
        leyenda_surface = font_leyenda.render(leyenda_text, True, NEGRO)
        pantalla.blit(leyenda_surface, (ANCHO//2 - leyenda_surface.get_width()//2, 95))
        
        # Área de pasos con scroll
        pasos_rect = pygame.Rect(50, 120, ANCHO - 100, ALTO - 180)
        pygame.draw.rect(pantalla, BLANCO, pasos_rect)
        pygame.draw.rect(pantalla, NEGRO, pasos_rect, 3)
        
        # Clip para el área de pasos
        pantalla.set_clip(pasos_rect)
        
        font_paso = pygame.font.Font(None, 24)
        font_numero = pygame.font.Font(None, 20)
        y_pos = 140 - self.scroll_y
        
        nombres_torres = ["Torre A", "Torre B", "Torre C"]
        
        for i, (origen, destino) in enumerate(self.solucion):
            if y_pos > 100 and y_pos < ALTO - 40:  # Solo dibujar si está visible
                # Fondo alternado para cada paso
                if i % 2 == 0:
                    paso_rect = pygame.Rect(60, y_pos - 5, ANCHO - 120, 30)
                    pygame.draw.rect(pantalla, AMARILLO_CLARO, paso_rect)
                
                # Número del paso
                numero_text = font_numero.render(f"{i+1:2d}.", True, NEGRO)
                pantalla.blit(numero_text, (70, y_pos))
                
                # Encontrar qué disco se está moviendo
                disco_movido = None
                for j, movimiento in enumerate(self.movimientos):
                    if j == i:
                        disco_movido = movimiento[2]
                        break
                
                if disco_movido:
                    color_name = self.obtener_nombre_disco(disco_movido)
                    # Dibujar un pequeño disco como referencia
                    disco_mini_rect = pygame.Rect(110, y_pos + 5, 20 + disco_movido * 3, 15)
                    pygame.draw.rect(pantalla, COLORES_DISCOS[disco_movido - 1], disco_mini_rect)
                    pygame.draw.rect(pantalla, NEGRO, disco_mini_rect, 1)
                    
                    paso_text = f"Mover disco {color_name} de {nombres_torres[origen]} a {nombres_torres[destino]}"
                else:
                    paso_text = f"Mover de {nombres_torres[origen]} a {nombres_torres[destino]}"
                
                texto = font_paso.render(paso_text, True, NEGRO)
                pantalla.blit(texto, (150, y_pos))
            
            y_pos += 35
        
        # Quitar el clip
        pantalla.set_clip(None)
        
        # Barra de scroll si es necesaria
        total_height = len(self.solucion) * 35
        if total_height > pasos_rect.height:
            scroll_bar_height = max(20, (pasos_rect.height * pasos_rect.height) // total_height)
            scroll_bar_y = pasos_rect.y + (self.scroll_y * pasos_rect.height) // total_height
            scroll_rect = pygame.Rect(pasos_rect.right - 15, scroll_bar_y, 10, scroll_bar_height)
            pygame.draw.rect(pantalla, GRIS, scroll_rect)
        
        # Estadísticas
        stats_y = ALTO - 50
        font_stats = pygame.font.Font(None, 22)
        
        # Crear un fondo para las estadísticas
        stats_rect = pygame.Rect(50, stats_y - 5, ANCHO - 100, 40)
        pygame.draw.rect(pantalla, VERDE_CLARO, stats_rect)
        pygame.draw.rect(pantalla, NEGRO, stats_rect, 2)
        
        stats_text = f"📊 Total: {len(self.solucion)} movimientos | Mínimo teórico: {2**NUM_DISCOS - 1} | Eficiencia: 100%"
        stats_surface = font_stats.render(stats_text, True, NEGRO)
        pantalla.blit(stats_surface, (60, stats_y))
        
        # Instrucciones
        font_instrucciones = pygame.font.Font(None, 20)
        instrucciones = [
            "🔄 Use las flechas ↑↓ para navegar | 🔙 ESPACIO: volver al inicio | ❌ ESC: salir"
        ]
        
        for i, instruccion in enumerate(instrucciones):
            inst_surface = font_instrucciones.render(instruccion, True, NEGRO)
            pantalla.blit(inst_surface, (ANCHO//2 - inst_surface.get_width()//2, stats_y + 25))
        
        pygame.display.flip()
    
    def dibujar(self, pantalla):
        """Dibuja todo el estado actual del juego"""
        pantalla.fill(BLANCO)
        
        # Título
        font_titulo = pygame.font.Font(None, 48)
        titulo = font_titulo.render("Torres de Hanoi - 5 Discos", True, NEGRO)
        pantalla.blit(titulo, (ANCHO//2 - titulo.get_width()//2, 30))
        
        # Leyenda de colores en la pantalla principal
        font_leyenda = pygame.font.Font(None, 18)
        leyenda_text = "Verde (pequeño) → Naranja → Lila → Azul → Rojo (grande)"
        leyenda_surface = font_leyenda.render(leyenda_text, True, NEGRO)
        pantalla.blit(leyenda_surface, (ANCHO//2 - leyenda_surface.get_width()//2, 80))
        
        # Etiquetas de las torres
        font_label = pygame.font.Font(None, 32)
        labels = ["Torre A", "Torre B", "Torre C"]
        for i, label in enumerate(labels):
            texto = font_label.render(label, True, NEGRO)
            pantalla.blit(texto, (TORRES_X[i] - texto.get_width()//2, 520))
        
        # Dibujar las tres torres
        for i in range(3):
            self.dibujar_torre(pantalla, TORRES_X[i], TORRE_Y, self.torres[i])
        
        # Información de movimientos
        font_info = pygame.font.Font(None, 24)
        info_text = f"Movimientos realizados: {len(self.movimientos)}"
        info_surface = font_info.render(info_text, True, NEGRO)
        pantalla.blit(info_surface, (10, 10))
        
        if self.solucion:
            total_text = f"Total de movimientos: {len(self.solucion)}"
            total_surface = font_info.render(total_text, True, NEGRO)
            pantalla.blit(total_surface, (10, 35))
        
        # Instrucciones
        if not self.animando and not self.solucion:
            instrucciones = [
                "Presiona ESPACIO para resolver automáticamente",
                "Presiona ESC para salir"
            ]
            for i, instruccion in enumerate(instrucciones):
                inst_surface = font_info.render(instruccion, True, NEGRO)
                pantalla.blit(inst_surface, (10, ALTO - 60 + i * 25))
        
        pygame.display.flip()
    
    def animar_solucion(self, pantalla, clock):
        """Anima la solución paso a paso"""
        if not self.solucion:
            self.resolver(NUM_DISCOS, 0, 2, 1)
        
        for movimiento in self.solucion:
            origen, destino = movimiento
            
            # Verificar eventos para poder cerrar la ventana
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return False
            
            disco = self.mover_disco(origen, destino)
            if disco:
                self.movimientos.append((origen, destino, disco))
            
            self.dibujar(pantalla)
        
            time.sleep(0.8)
            clock.tick(60)
        
        font_fin = pygame.font.Font(None, 36)
        mensaje = font_fin.render("¡Resuelto! Mostrando pasos...", True, NEGRO)
        pantalla.blit(mensaje, (ANCHO//2 - mensaje.get_width()//2, 100))
        pygame.display.flip()
        time.sleep(1.5)
        
        self.mostrar_pasos = True
        
        return True
    
    def manejar_scroll(self, direccion):
        """Maneja el scroll en la pantalla de pasos"""
        total_height = len(self.solucion) * 35
        max_scroll = max(0, total_height - (ALTO - 300))
        
        if direccion == "up":
            self.scroll_y = max(0, self.scroll_y - 50)
        elif direccion == "down":
            self.scroll_y = min(max_scroll, self.scroll_y + 50)
    
    def reiniciar(self):
        """Reinicia el juego al estado inicial"""
        self.torres = [list(range(NUM_DISCOS, 0, -1)), [], []]
        self.movimientos = []
        self.solucion = []
        self.animando = False
        self.mostrar_pasos = False
        self.scroll_y = 0

def main():
    clock = pygame.time.Clock()
    juego = TorresHanoi()
    running = True
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    if juego.mostrar_pasos:
                        juego.reiniciar()
                    elif not juego.animando:
                        juego.animando = True
                        if not juego.animar_solucion(pantalla, clock):
                            running = False
                        juego.animando = False
                elif event.key == pygame.K_UP and juego.mostrar_pasos:
                    juego.manejar_scroll("up")
                elif event.key == pygame.K_DOWN and juego.mostrar_pasos:
                    juego.manejar_scroll("down")
        
        if juego.mostrar_pasos:
            juego.dibujar_pasos(pantalla)
        elif not juego.animando:
            juego.dibujar(pantalla)
        
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()