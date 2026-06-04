import flet as ft
import random
import threading
import time

def main(page: ft.Page):
    # Configuración de la página / PWA
    page.title = "Panel de Estacionamiento - Pablo Joel Matías Toledo"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.LIGHT
    
    CAPACIDAD_TOTAL = 150

    # Componentes Visuales (UI)
    titulo = ft.Text("Panel de Estacionamiento", size=28, weight=ft.FontWeight.BOLD, color="#2c3e50")
    autor = ft.Text("Alumno: Pablo Joel Matías Toledo", size=14, color="#7f8c8d", weight=ft.FontWeight.W_500)
    
    # Tarjetas de estado
    lbl_disponibles = ft.Text("0", size=32, weight=ft.FontWeight.BOLD, color="#ffffff")
    lbl_ocupados = ft.Text("0", size=32, weight=ft.FontWeight.BOLD, color="#ffffff")
    
    card_disponibles = ft.Container(
        content=ft.Column([
            ft.Text("Disponibles", color="#ffffff", weight=ft.FontWeight.W_600),
            lbl_disponibles
        ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        bgcolor="#2ecc71", padding=20, border_radius=10, expand=True
    )

    card_ocupados = ft.Container(
        content=ft.Column([
            ft.Text("Ocupados", color="#ffffff", weight=ft.FontWeight.W_600),
            lbl_ocupados
        ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        bgcolor="#e74c3c", padding=20, border_radius=10, expand=True
    )

    # Barra de progreso para el porcentaje :)
    lbl_porcentaje = ft.Text("Porcentaje de Ocupación: 0%", size=16, weight=ft.FontWeight.W_600)
    barra_progreso = ft.ProgressBar(value=0.0, color="#3498db", bgcolor="#e2e8f0", height=20)
    
    # Footer de actualización!
    spinner = ft.ProgressRing(width=16, height=16, stroke_width=2)
    txt_footer = ft.Text("Actualizando simulación cada 3 segundos...", size=12, color="#95a5a6")

    
    panel_principal = ft.Container(
        content=ft.Column([
            titulo,
            autor,
            ft.Divider(height=1, color="#eee"),
            ft.Row([card_disponibles, card_ocupados], spacing=15),
            ft.Container(height=10), # Espaciador vertical seguro
            lbl_porcentaje,
            ft.Container(content=barra_progreso, border_radius=10, clip_behavior=ft.ClipBehavior.ANTI_ALIAS),
            ft.Container(height=10), # Espaciador vertical seguro
            ft.Row([spinner, txt_footer], alignment=ft.MainAxisAlignment.CENTER, spacing=10)
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=15),
        bgcolor="#ffffff",
        padding=30,
        border_radius=15,
        shadow=ft.BoxShadow(blur_radius=25, color="#10000000"),
        width=450
    )

    page.add(panel_principal)

    # Lógica de simulación en tiempo real 
    def simular_estacionamiento():
        while True:
            try:
                # Simulación de datos aleatorios como se pide 
                ocupados = random.randint(0, CAPACIDAD_TOTAL)
                disponibles = CAPACIDAD_TOTAL - ocupados
                porcentaje = (ocupados / CAPACIDAD_TOTAL)

                # Actualizar textos en la pantalla 
                lbl_disponibles.value = str(disponibles)
                lbl_ocupados.value = str(ocupados)
                lbl_porcentaje.value = f"Porcentaje de Ocupación: {porcentaje * 100:.1f}%"
                barra_progreso.value = porcentaje

                # Cambio dinámico de color según la ocupación como en semaforo 
                if porcentaje < 0.5:
                    barra_progreso.color = "#2ecc71" # Verde
                elif 0.5 <= porcentaje < 0.85:
                    barra_progreso.color = "#f1c40f" # Amarillo
                else:
                    barra_progreso.color = "#e74c3c" # Rojo

                # Actualiza 
                page.update()
            except Exception:
                break
            
            # Esperar 3 segundos para el siguiente ciclo
            time.sleep(3)

    # Ejecutar la simulación en un hilo secundario
    hilo = threading.Thread(target=simular_estacionamiento, daemon=True)
    hilo.start()

# Ejecución usando el puerto libre en mi caso fue el 85+0
if __name__ == "__main__":
    ft.app(target=main, port=8560, view=ft.AppView.WEB_BROWSER)