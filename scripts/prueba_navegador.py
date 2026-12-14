"""Prueba de extremo a extremo con Chromium para Huerto escolar."""
import time
import urllib.request

from playwright.sync_api import sync_playwright

BASE_URL = "http://127.0.0.1:8000"
PASSWORD = "HuertoSeguro2026!"

def esperar_servidor():
    for _ in range(60):
        try:
            urllib.request.urlopen(f"{BASE_URL}/registro/", timeout=2)
            return
        except Exception:
            time.sleep(1)
    raise RuntimeError("El servidor Django no respondió en 60 segundos.")

def registrar(page, username, email):
    page.goto(f"{BASE_URL}/registro/")
    page.locator("#id_username").fill(username)
    page.locator("#id_email").fill(email)
    page.locator("#id_password1").fill(PASSWORD)
    page.locator("#id_password2").fill(PASSWORD)
    page.get_by_role("button", name="Crear mi cuenta").click()
    page.wait_for_url(f"{BASE_URL}/")
    assert page.locator("h1").inner_text() == "Mis cultivos"

def main():
    esperar_servidor()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page(viewport={"width": 1365, "height": 900})

        # Cuenta 1: registro, creación de cultivo y visualización.
        registrar(page, "ana_browser", "ana.browser@example.com")
        page.goto(f"{BASE_URL}/cultivos/nuevo/")
        page.locator("#id_nombre").fill("Tomate de prueba")
        page.locator("#id_categoria").select_option("Hortaliza")
        page.locator("#id_fecha_siembra").fill("2026-12-14")
        page.locator("#id_descripcion").fill("Cultivo creado con Chromium.")
        page.get_by_role("button", name="Guardar cultivo").click()
        page.wait_for_url(f"{BASE_URL}/")
        assert "Tomate de prueba" in page.locator("body").inner_text()

        # Cerrar sesión y crear una segunda cuenta.
        page.get_by_role("button", name="Cerrar sesión").click()
        page.wait_for_url(f"{BASE_URL}/login/")
        registrar(page, "luis_browser", "luis.browser@example.com")

        # La segunda cuenta no debe ver el cultivo de Ana.
        body = page.locator("body").inner_text()
        assert "Tomate de prueba" not in body
        assert "Aún no tienes cultivos" in body

        # Probar de nuevo el inicio de sesión de la primera cuenta.
        page.get_by_role("button", name="Cerrar sesión").click()
        page.wait_for_url(f"{BASE_URL}/login/")
        page.locator("#id_username").fill("ana_browser")
        page.locator("#id_password").fill(PASSWORD)
        page.get_by_role("button", name="Entrar al huerto").click()
        page.wait_for_url(f"{BASE_URL}/")
        assert "Tomate de prueba" in page.locator("body").inner_text()

        page.screenshot(path="huerto-escolar-browser.png", full_page=True)
        browser.close()

    print("OK: Chromium completó registro, login, logout, creación de cultivo y aislamiento entre usuarios.")
    print("Captura guardada en huerto-escolar-browser.png")

if __name__ == "__main__":
    main()
