import math

def distance(x, y):
    """Обчислює відстань від точки до початку координат."""
    return math.sqrt(x**2 + y**2)

def translate(text, lang):
    translations = {
        "uk": {
            "lang": "Мова",
            "coordA": "Координати точки A (x, y):",
            "coordB": "Координати точки B (x, y):",
            "distA": "Відстань до точки A:",
            "distB": "Відстань до точки B:",
            "biggerA": "Відстань до точки A більша.",
            "biggerB": "Відстань до точки B більша.",
            "equal": "Відстані однакові.",
            "save": "Дані збережено у файл"
        },

        "en": {
            "lang": "Language",
            "coordA": "Coordinates of point A (x, y):",
            "coordB": "Coordinates of point B (x, y):",
            "distA": "Distance to point A:",
            "distB": "Distance to point B:",
            "biggerA": "Point A is farther from origin.",
            "biggerB": "Point B is farther from origin.",
            "equal": "Distances are equal.",
            "save": "Data saved to file"
        }
    }

    return translations.get(lang, translations["uk"]).get(text, text)