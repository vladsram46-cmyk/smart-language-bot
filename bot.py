from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)

from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters,
    ContextTypes,
)

from gtts import gTTS
import random
import json
import os
import edge_tts
TOKEN = "8617548162:AAEkiYmFC4vD4dwHPsvErsGGQWCBmSmq9VM"


english_words = [
    {"word": "apple", "translate": "яблуко"},
    {"word": "house", "translate": "будинок"},
    {"word": "cat", "translate": "кіт"},
    {"word": "dog", "translate": "собака"},
    {"word": "book", "translate": "книга"},
    {"word": "table", "translate": "стіл"},
    {"word": "chair", "translate": "стілець"},
    {"word": "water", "translate": "вода"},
    {"word": "bread", "translate": "хліб"},
    {"word": "milk", "translate": "молоко"},
    {"word": "sun", "translate": "сонце"},
    {"word": "moon", "translate": "місяць"},
    {"word": "star", "translate": "зірка"},
    {"word": "car", "translate": "машина"},
    {"word": "road", "translate": "дорога"},
    {"word": "school", "translate": "школа"},
    {"word": "teacher", "translate": "вчитель"},
    {"word": "student", "translate": "студент"},
    {"word": "computer", "translate": "комп'ютер"},
    {"word": "phone", "translate": "телефон"},
    {"word": "window", "translate": "вікно"},
    {"word": "door", "translate": "двері"},
    {"word": "city", "translate": "місто"},
    {"word": "village", "translate": "село"},
    {"word": "river", "translate": "річка"},
    {"word": "mountain", "translate": "гора"},
    {"word": "tree", "translate": "дерево"},
    {"word": "flower", "translate": "квітка"},
    {"word": "bird", "translate": "птах"},
    {"word": "fish", "translate": "риба"},
    {"word": "friend", "translate": "друг"},
    {"word": "family", "translate": "сім'я"},
    {"word": "mother", "translate": "мама"},
    {"word": "father", "translate": "тато"},
    {"word": "brother", "translate": "брат"},
    {"word": "sister", "translate": "сестра"},
    {"word": "baby", "translate": "дитина"},
    {"word": "food", "translate": "їжа"},
    {"word": "coffee", "translate": "кава"},
    {"word": "tea", "translate": "чай"},
    {"word": "sugar", "translate": "цукор"},
    {"word": "salt", "translate": "сіль"},
    {"word": "paper", "translate": "папір"},
    {"word": "pen", "translate": "ручка"},
    {"word": "pencil", "translate": "олівець"},
    {"word": "bag", "translate": "сумка"},
    {"word": "shirt", "translate": "сорочка"},
    {"word": "shoes", "translate": "взуття"},
    {"word": "money", "translate": "гроші"},
    {"word": "market", "translate": "ринок"},
    {"word": "shop", "translate": "магазин"},
    {"word": "hospital", "translate": "лікарня"},
    {"word": "doctor", "translate": "лікар"},
    {"word": "nurse", "translate": "медсестра"},
    {"word": "music", "translate": "музика"},
    {"word": "movie", "translate": "фільм"},
    {"word": "game", "translate": "гра"},
    {"word": "sport", "translate": "спорт"},
    {"word": "ball", "translate": "м'яч"},
    {"word": "train", "translate": "потяг"},
    {"word": "plane", "translate": "літак"},
    {"word": "boat", "translate": "човен"},
    {"word": "beach", "translate": "пляж"},
    {"word": "sea", "translate": "море"},
    {"word": "rain", "translate": "дощ"},
    {"word": "snow", "translate": "сніг"},
    {"word": "wind", "translate": "вітер"},
    {"word": "fire", "translate": "вогонь"},
    {"word": "earth", "translate": "земля"},
    {"word": "sky", "translate": "небо"},
    {"word": "love", "translate": "любов"},
    {"word": "happiness", "translate": "щастя"},
    {"word": "dream", "translate": "мрія"},
    {"word": "hope", "translate": "надія"},
    {"word": "work", "translate": "робота"},
    {"word": "profession", "translate": "професія"},
    {"word": "boss", "translate": "начальник"},
    {"word": "meeting", "translate": "зустріч"},
    {"word": "travel", "translate": "подорож"},
    {"word": "ticket", "translate": "квиток"},
    {"word": "hotel", "translate": "готель"},
    {"word": "room", "translate": "кімната"},
    {"word": "bed", "translate": "ліжко"},
    {"word": "kitchen", "translate": "кухня"},
    {"word": "bathroom", "translate": "ванна"},
    {"word": "garden", "translate": "сад"},
    {"word": "farm", "translate": "ферма"},
    {"word": "animal", "translate": "тварина"},
    {"word": "horse", "translate": "кінь"},
    {"word": "cow", "translate": "корова"},
    {"word": "pig", "translate": "свиня"},
    {"word": "chicken", "translate": "курка"},
    {"word": "egg", "translate": "яйце"},
    {"word": "cheese", "translate": "сир"},
    {"word": "fruit", "translate": "фрукт"},
    {"word": "vegetable", "translate": "овоч"},
    {"word": "potato", "translate": "картопля"},
    {"word": "tomato", "translate": "помідор"},
    {"word": "onion", "translate": "цибуля"},
    {"word": "pepper", "translate": "перець"},
    {"word": "beautiful", "translate": "гарний"},
]

german_words = [
    {"word": "haus", "translate": "будинок"},
    {"word": "katze", "translate": "кіт"},
    {"word": "apfel", "translate": "яблуко"},
    {"word": "hund", "translate": "собака"},
    {"word": "buch", "translate": "книга"},
    {"word": "tisch", "translate": "стіл"},
    {"word": "stuhl", "translate": "стілець"},
    {"word": "wasser", "translate": "вода"},
    {"word": "brot", "translate": "хліб"},
    {"word": "milch", "translate": "молоко"},
    {"word": "sonne", "translate": "сонце"},
    {"word": "mond", "translate": "місяць"},
    {"word": "stern", "translate": "зірка"},
    {"word": "auto", "translate": "машина"},
    {"word": "straße", "translate": "дорога"},
    {"word": "schule", "translate": "школа"},
    {"word": "lehrer", "translate": "вчитель"},
    {"word": "student", "translate": "студент"},
    {"word": "computer", "translate": "комп'ютер"},
    {"word": "telefon", "translate": "телефон"},
    {"word": "fenster", "translate": "вікно"},
    {"word": "tür", "translate": "двері"},
    {"word": "stadt", "translate": "місто"},
    {"word": "dorf", "translate": "село"},
    {"word": "fluss", "translate": "річка"},
    {"word": "berg", "translate": "гора"},
    {"word": "baum", "translate": "дерево"},
    {"word": "blume", "translate": "квітка"},
    {"word": "vogel", "translate": "птах"},
    {"word": "fisch", "translate": "риба"},
    {"word": "freund", "translate": "друг"},
    {"word": "familie", "translate": "сім'я"},
    {"word": "mutter", "translate": "мама"},
    {"word": "vater", "translate": "тато"},
    {"word": "bruder", "translate": "брат"},
    {"word": "schwester", "translate": "сестра"},
    {"word": "baby", "translate": "дитина"},
    {"word": "essen", "translate": "їжа"},
    {"word": "kaffee", "translate": "кава"},
    {"word": "tee", "translate": "чай"},
    {"word": "zucker", "translate": "цукор"},
    {"word": "salz", "translate": "сіль"},
    {"word": "papier", "translate": "папір"},
    {"word": "stift", "translate": "ручка"},
    {"word": "bleistift", "translate": "олівець"},
    {"word": "tasche", "translate": "сумка"},
    {"word": "hemd", "translate": "сорочка"},
    {"word": "schuhe", "translate": "взуття"},
    {"word": "geld", "translate": "гроші"},
    {"word": "markt", "translate": "ринок"},
    {"word": "laden", "translate": "магазин"},
    {"word": "krankenhaus", "translate": "лікарня"},
    {"word": "arzt", "translate": "лікар"},
    {"word": "krankenschwester", "translate": "медсестра"},
    {"word": "musik", "translate": "музика"},
    {"word": "film", "translate": "фільм"},
    {"word": "spiel", "translate": "гра"},
    {"word": "sport", "translate": "спорт"},
    {"word": "ball", "translate": "м'яч"},
    {"word": "zug", "translate": "потяг"},
    {"word": "flugzeug", "translate": "літак"},
    {"word": "boot", "translate": "човен"},
    {"word": "strand", "translate": "пляж"},
    {"word": "meer", "translate": "море"},
    {"word": "regen", "translate": "дощ"},
    {"word": "schnee", "translate": "сніг"},
    {"word": "wind", "translate": "вітер"},
    {"word": "feuer", "translate": "вогонь"},
    {"word": "erde", "translate": "земля"},
    {"word": "himmel", "translate": "небо"},
    {"word": "liebe", "translate": "любов"},
    {"word": "glück", "translate": "щастя"},
    {"word": "traum", "translate": "мрія"},
    {"word": "hoffnung", "translate": "надія"},
    {"word": "arbeit", "translate": "робота"},
    {"word": "beruf", "translate": "професія"},
    {"word": "chef", "translate": "начальник"},
    {"word": "treffen", "translate": "зустріч"},
    {"word": "reise", "translate": "подорож"},
    {"word": "ticket", "translate": "квиток"},
    {"word": "hotel", "translate": "готель"},
    {"word": "zimmer", "translate": "кімната"},
    {"word": "bett", "translate": "ліжко"},
    {"word": "küche", "translate": "кухня"},
    {"word": "badezimmer", "translate": "ванна"},
    {"word": "garten", "translate": "сад"},
    {"word": "bauernhof", "translate": "ферма"},
    {"word": "tier", "translate": "тварина"},
    {"word": "pferd", "translate": "кінь"},
    {"word": "kuh", "translate": "корова"},
    {"word": "schwein", "translate": "свиня"},
    {"word": "huhn", "translate": "курка"},
    {"word": "ei", "translate": "яйце"},
    {"word": "käse", "translate": "сир"},
    {"word": "frucht", "translate": "фрукт"},
    {"word": "gemüse", "translate": "овоч"},
    {"word": "kartoffel", "translate": "картопля"},
    {"word": "tomate", "translate": "помідор"},
    {"word": "zwiebel", "translate": "цибуля"},
    {"word": "pfeffer", "translate": "перець"},
    {"word": "schön", "translate": "гарний"},
]

italian_words = [
    {"word": "casa", "translate": "будинок"},
    {"word": "gatto", "translate": "кіт"},
    {"word": "mela", "translate": "яблуко"},
    {"word": "cane", "translate": "собака"},
    {"word": "libro", "translate": "книга"},
    {"word": "tavolo", "translate": "стіл"},
    {"word": "sedia", "translate": "стілець"},
    {"word": "acqua", "translate": "вода"},
    {"word": "pane", "translate": "хліб"},
    {"word": "latte", "translate": "молоко"},
    {"word": "sole", "translate": "сонце"},
    {"word": "luna", "translate": "місяць"},
    {"word": "stella", "translate": "зірка"},
    {"word": "macchina", "translate": "машина"},
    {"word": "strada", "translate": "дорога"},
    {"word": "scuola", "translate": "школа"},
    {"word": "insegnante", "translate": "вчитель"},
    {"word": "studente", "translate": "студент"},
    {"word": "computer", "translate": "комп'ютер"},
    {"word": "telefono", "translate": "телефон"},
    {"word": "finestra", "translate": "вікно"},
    {"word": "porta", "translate": "двері"},
    {"word": "città", "translate": "місто"},
    {"word": "villaggio", "translate": "село"},
    {"word": "fiume", "translate": "річка"},
    {"word": "montagna", "translate": "гора"},
    {"word": "albero", "translate": "дерево"},
    {"word": "fiore", "translate": "квітка"},
    {"word": "uccello", "translate": "птах"},
    {"word": "pesce", "translate": "риба"},
    {"word": "amico", "translate": "друг"},
    {"word": "famiglia", "translate": "сім'я"},
    {"word": "madre", "translate": "мама"},
    {"word": "padre", "translate": "тато"},
    {"word": "fratello", "translate": "брат"},
    {"word": "sorella", "translate": "сестра"},
    {"word": "bambino", "translate": "дитина"},
    {"word": "cibo", "translate": "їжа"},
    {"word": "caffè", "translate": "кава"},
    {"word": "tè", "translate": "чай"},
    {"word": "zucchero", "translate": "цукор"},
    {"word": "sale", "translate": "сіль"},
    {"word": "carta", "translate": "папір"},
    {"word": "penna", "translate": "ручка"},
    {"word": "matita", "translate": "олівець"},
    {"word": "borsa", "translate": "сумка"},
    {"word": "camicia", "translate": "сорочка"},
    {"word": "scarpe", "translate": "взуття"},
    {"word": "soldi", "translate": "гроші"},
    {"word": "mercato", "translate": "ринок"},
    {"word": "negozio", "translate": "магазин"},
    {"word": "ospedale", "translate": "лікарня"},
    {"word": "dottore", "translate": "лікар"},
    {"word": "infermiera", "translate": "медсестра"},
    {"word": "musica", "translate": "музика"},
    {"word": "film", "translate": "фільм"},
    {"word": "gioco", "translate": "гра"},
    {"word": "sport", "translate": "спорт"},
    {"word": "palla", "translate": "м'яч"},
    {"word": "treno", "translate": "потяг"},
    {"word": "aereo", "translate": "літак"},
    {"word": "barca", "translate": "човен"},
    {"word": "spiaggia", "translate": "пляж"},
    {"word": "mare", "translate": "море"},
    {"word": "pioggia", "translate": "дощ"},
    {"word": "neve", "translate": "сніг"},
    {"word": "vento", "translate": "вітер"},
    {"word": "fuoco", "translate": "вогонь"},
    {"word": "terra", "translate": "земля"},
    {"word": "cielo", "translate": "небо"},
    {"word": "amore", "translate": "любов"},
    {"word": "felicità", "translate": "щастя"},
    {"word": "sogno", "translate": "мрія"},
    {"word": "speranza", "translate": "надія"},
    {"word": "lavoro", "translate": "робота"},
    {"word": "professione", "translate": "професія"},
    {"word": "capo", "translate": "начальник"},
    {"word": "incontro", "translate": "зустріч"},
    {"word": "viaggio", "translate": "подорож"},
    {"word": "biglietto", "translate": "квиток"},
    {"word": "hotel", "translate": "готель"},
    {"word": "stanza", "translate": "кімната"},
    {"word": "letto", "translate": "ліжко"},
    {"word": "cucina", "translate": "кухня"},
    {"word": "bagno", "translate": "ванна"},
    {"word": "giardino", "translate": "сад"},
    {"word": "fattoria", "translate": "ферма"},
    {"word": "animale", "translate": "тварина"},
    {"word": "cavallo", "translate": "кінь"},
    {"word": "mucca", "translate": "корова"},
    {"word": "maiale", "translate": "свиня"},
    {"word": "pollo", "translate": "курка"},
    {"word": "uovo", "translate": "яйце"},
    {"word": "formaggio", "translate": "сир"},
    {"word": "frutta", "translate": "фрукт"},
    {"word": "verdura", "translate": "овоч"},
    {"word": "patata", "translate": "картопля"},
    {"word": "pomodoro", "translate": "помідор"},
    {"word": "cipolla", "translate": "цибуля"},
    {"word": "pepe", "translate": "перець"},
    {"word": "bello", "translate": "гарний"},
]

french_words = [
    {"word": "maison", "translate": "будинок"},
    {"word": "chat", "translate": "кіт"},
    {"word": "pomme", "translate": "яблуко"},
    {"word": "chien", "translate": "собака"},
    {"word": "livre", "translate": "книга"},
    {"word": "table", "translate": "стіл"},
    {"word": "chaise", "translate": "стілець"},
    {"word": "eau", "translate": "вода"},
    {"word": "pain", "translate": "хліб"},
    {"word": "lait", "translate": "молоко"},
    {"word": "soleil", "translate": "сонце"},
    {"word": "lune", "translate": "місяць"},
    {"word": "étoile", "translate": "зірка"},
    {"word": "voiture", "translate": "машина"},
    {"word": "route", "translate": "дорога"},
    {"word": "école", "translate": "школа"},
    {"word": "professeur", "translate": "вчитель"},
    {"word": "étudiant", "translate": "студент"},
    {"word": "ordinateur", "translate": "комп'ютер"},
    {"word": "téléphone", "translate": "телефон"},
    {"word": "fenêtre", "translate": "вікно"},
    {"word": "porte", "translate": "двері"},
    {"word": "ville", "translate": "місто"},
    {"word": "village", "translate": "село"},
    {"word": "rivière", "translate": "річка"},
    {"word": "montagne", "translate": "гора"},
    {"word": "arbre", "translate": "дерево"},
    {"word": "fleur", "translate": "квітка"},
    {"word": "oiseau", "translate": "птах"},
    {"word": "poisson", "translate": "риба"},
    {"word": "ami", "translate": "друг"},
    {"word": "famille", "translate": "сім'я"},
    {"word": "mère", "translate": "мама"},
    {"word": "père", "translate": "тато"},
    {"word": "frère", "translate": "брат"},
    {"word": "sœur", "translate": "сестра"},
    {"word": "bébé", "translate": "дитина"},
    {"word": "nourriture", "translate": "їжа"},
    {"word": "café", "translate": "кава"},
    {"word": "thé", "translate": "чай"},
    {"word": "sucre", "translate": "цукор"},
    {"word": "sel", "translate": "сіль"},
    {"word": "papier", "translate": "папір"},
    {"word": "stylo", "translate": "ручка"},
    {"word": "crayon", "translate": "олівець"},
    {"word": "sac", "translate": "сумка"},
    {"word": "chemise", "translate": "сорочка"},
    {"word": "chaussures", "translate": "взуття"},
    {"word": "argent", "translate": "гроші"},
    {"word": "marché", "translate": "ринок"},
    {"word": "magasin", "translate": "магазин"},
    {"word": "hôpital", "translate": "лікарня"},
    {"word": "docteur", "translate": "лікар"},
    {"word": "infirmière", "translate": "медсестра"},
    {"word": "musique", "translate": "музика"},
    {"word": "film", "translate": "фільм"},
    {"word": "jeu", "translate": "гра"},
    {"word": "sport", "translate": "спорт"},
    {"word": "balle", "translate": "м'яч"},
    {"word": "train", "translate": "потяг"},
    {"word": "avion", "translate": "літак"},
    {"word": "bateau", "translate": "човен"},
    {"word": "plage", "translate": "пляж"},
    {"word": "mer", "translate": "море"},
    {"word": "pluie", "translate": "дощ"},
    {"word": "neige", "translate": "сніг"},
    {"word": "vent", "translate": "вітер"},
    {"word": "feu", "translate": "вогонь"},
    {"word": "terre", "translate": "земля"},
    {"word": "ciel", "translate": "небо"},
    {"word": "amour", "translate": "любов"},
    {"word": "bonheur", "translate": "щастя"},
    {"word": "rêve", "translate": "мрія"},
    {"word": "espoir", "translate": "надія"},
    {"word": "travail", "translate": "робота"},
    {"word": "profession", "translate": "професія"},
    {"word": "chef", "translate": "начальник"},
    {"word": "réunion", "translate": "зустріч"},
    {"word": "voyage", "translate": "подорож"},
    {"word": "billet", "translate": "квиток"},
    {"word": "hôtel", "translate": "готель"},
    {"word": "chambre", "translate": "кімната"},
    {"word": "lit", "translate": "ліжко"},
    {"word": "cuisine", "translate": "кухня"},
    {"word": "salle de bain", "translate": "ванна"},
    {"word": "jardin", "translate": "сад"},
    {"word": "ferme", "translate": "ферма"},
    {"word": "animal", "translate": "тварина"},
    {"word": "cheval", "translate": "кінь"},
    {"word": "vache", "translate": "корова"},
    {"word": "cochon", "translate": "свиня"},
    {"word": "poulet", "translate": "курка"},
    {"word": "œuf", "translate": "яйце"},
    {"word": "fromage", "translate": "сир"},
    {"word": "fruit", "translate": "фрукт"},
    {"word": "légume", "translate": "овоч"},
    {"word": "pomme de terre", "translate": "картопля"},
    {"word": "tomate", "translate": "помідор"},
    {"word": "oignon", "translate": "цибуля"},
    {"word": "poivre", "translate": "перець"},
    {"word": "beau", "translate": "гарний"},
]

spanish_words = [
    {"word": "casa", "translate": "будинок"},
    {"word": "gato", "translate": "кіт"},
    {"word": "manzana", "translate": "яблуко"},
    {"word": "perro", "translate": "собака"},
    {"word": "libro", "translate": "книга"},
    {"word": "mesa", "translate": "стіл"},
    {"word": "silla", "translate": "стілець"},
    {"word": "agua", "translate": "вода"},
    {"word": "pan", "translate": "хліб"},
    {"word": "leche", "translate": "молоко"},
    {"word": "sol", "translate": "сонце"},
    {"word": "luna", "translate": "місяць"},
    {"word": "estrella", "translate": "зірка"},
    {"word": "coche", "translate": "машина"},
    {"word": "carretera", "translate": "дорога"},
    {"word": "escuela", "translate": "школа"},
    {"word": "profesor", "translate": "вчитель"},
    {"word": "estudiante", "translate": "студент"},
    {"word": "computadora", "translate": "комп'ютер"},
    {"word": "teléfono", "translate": "телефон"},
    {"word": "ventana", "translate": "вікно"},
    {"word": "puerta", "translate": "двері"},
    {"word": "ciudad", "translate": "місто"},
    {"word": "pueblo", "translate": "село"},
    {"word": "río", "translate": "річка"},
    {"word": "montaña", "translate": "гора"},
    {"word": "árbol", "translate": "дерево"},
    {"word": "flor", "translate": "квітка"},
    {"word": "pájaro", "translate": "птах"},
    {"word": "pez", "translate": "риба"},
    {"word": "amigo", "translate": "друг"},
    {"word": "familia", "translate": "сім'я"},
    {"word": "madre", "translate": "мама"},
    {"word": "padre", "translate": "тато"},
    {"word": "hermano", "translate": "брат"},
    {"word": "hermana", "translate": "сестра"},
    {"word": "bebé", "translate": "дитина"},
    {"word": "comida", "translate": "їжа"},
    {"word": "café", "translate": "кава"},
    {"word": "té", "translate": "чай"},
    {"word": "azúcar", "translate": "цукор"},
    {"word": "sal", "translate": "сіль"},
    {"word": "papel", "translate": "папір"},
    {"word": "bolígrafo", "translate": "ручка"},
    {"word": "lápiz", "translate": "олівець"},
    {"word": "bolsa", "translate": "сумка"},
    {"word": "camisa", "translate": "сорочка"},
    {"word": "zapatos", "translate": "взуття"},
    {"word": "dinero", "translate": "гроші"},
    {"word": "mercado", "translate": "ринок"},
    {"word": "tienda", "translate": "магазин"},
    {"word": "hospital", "translate": "лікарня"},
    {"word": "doctor", "translate": "лікар"},
    {"word": "enfermera", "translate": "медсестра"},
    {"word": "música", "translate": "музика"},
    {"word": "película", "translate": "фільм"},
    {"word": "juego", "translate": "гра"},
    {"word": "deporte", "translate": "спорт"},
    {"word": "pelota", "translate": "м'яч"},
    {"word": "tren", "translate": "потяг"},
    {"word": "avión", "translate": "літак"},
    {"word": "barco", "translate": "човен"},
    {"word": "playa", "translate": "пляж"},
    {"word": "mar", "translate": "море"},
    {"word": "lluvia", "translate": "дощ"},
    {"word": "nieve", "translate": "сніг"},
    {"word": "viento", "translate": "вітер"},
    {"word": "fuego", "translate": "вогонь"},
    {"word": "tierra", "translate": "земля"},
    {"word": "cielo", "translate": "небо"},
    {"word": "amor", "translate": "любов"},
    {"word": "felicidad", "translate": "щастя"},
    {"word": "sueño", "translate": "мрія"},
    {"word": "esperanza", "translate": "надія"},
    {"word": "trabajo", "translate": "робота"},
    {"word": "profesión", "translate": "професія"},
    {"word": "jefe", "translate": "начальник"},
    {"word": "reunión", "translate": "зустріч"},
    {"word": "viaje", "translate": "подорож"},
    {"word": "boleto", "translate": "квиток"},
    {"word": "hotel", "translate": "готель"},
    {"word": "habitación", "translate": "кімната"},
    {"word": "cama", "translate": "ліжко"},
    {"word": "cocina", "translate": "кухня"},
    {"word": "baño", "translate": "ванна"},
    {"word": "jardín", "translate": "сад"},
    {"word": "granja", "translate": "ферма"},
    {"word": "animal", "translate": "тварина"},
    {"word": "caballo", "translate": "кінь"},
    {"word": "vaca", "translate": "корова"},
    {"word": "cerdo", "translate": "свиня"},
    {"word": "pollo", "translate": "курка"},
    {"word": "huevo", "translate": "яйце"},
    {"word": "queso", "translate": "сир"},
    {"word": "fruta", "translate": "фрукт"},
    {"word": "verdura", "translate": "овоч"},
    {"word": "patata", "translate": "картопля"},
    {"word": "tomate", "translate": "помідор"},
    {"word": "cebolla", "translate": "цибуля"},
    {"word": "pimienta", "translate": "перець"},
    {"word": "hermoso", "translate": "гарний"},
]

polish_words = [
    {"word": "dom", "translate": "будинок"},
    {"word": "kot", "translate": "кіт"},
    {"word": "jabłko", "translate": "яблуко"},
    {"word": "pies", "translate": "собака"},
    {"word": "książka", "translate": "книга"},
    {"word": "stół", "translate": "стіл"},
    {"word": "krzesło", "translate": "стілець"},
    {"word": "woda", "translate": "вода"},
    {"word": "chleb", "translate": "хліб"},
    {"word": "mleko", "translate": "молоко"},
    {"word": "słońce", "translate": "сонце"},
    {"word": "księżyc", "translate": "місяць"},
    {"word": "gwiazda", "translate": "зірка"},
    {"word": "samochód", "translate": "машина"},
    {"word": "droga", "translate": "дорога"},
    {"word": "szkoła", "translate": "школа"},
    {"word": "nauczyciel", "translate": "вчитель"},
    {"word": "student", "translate": "студент"},
    {"word": "komputer", "translate": "комп'ютер"},
    {"word": "telefon", "translate": "телефон"},
    {"word": "okno", "translate": "вікно"},
    {"word": "drzwi", "translate": "двері"},
    {"word": "miasto", "translate": "місто"},
    {"word": "wieś", "translate": "село"},
    {"word": "rzeka", "translate": "річка"},
    {"word": "góra", "translate": "гора"},
    {"word": "drzewo", "translate": "дерево"},
    {"word": "kwiat", "translate": "квітка"},
    {"word": "ptak", "translate": "птах"},
    {"word": "ryba", "translate": "риба"},
    {"word": "przyjaciel", "translate": "друг"},
    {"word": "rodzina", "translate": "сім'я"},
    {"word": "matka", "translate": "мама"},
    {"word": "ojciec", "translate": "тато"},
    {"word": "brat", "translate": "брат"},
    {"word": "siostra", "translate": "сестра"},
    {"word": "dziecko", "translate": "дитина"},
    {"word": "jedzenie", "translate": "їжа"},
    {"word": "kawa", "translate": "кава"},
    {"word": "herbata", "translate": "чай"},
    {"word": "cukier", "translate": "цукор"},
    {"word": "sól", "translate": "сіль"},
    {"word": "papier", "translate": "папір"},
    {"word": "długopis", "translate": "ручка"},
    {"word": "ołówek", "translate": "олівець"},
    {"word": "torba", "translate": "сумка"},
    {"word": "koszula", "translate": "сорочка"},
    {"word": "buty", "translate": "взуття"},
    {"word": "pieniądze", "translate": "гроші"},
    {"word": "rynek", "translate": "ринок"},
    {"word": "sklep", "translate": "магазин"},
    {"word": "szpital", "translate": "лікарня"},
    {"word": "lekarz", "translate": "лікар"},
    {"word": "pielęgniarka", "translate": "медсестра"},
    {"word": "muzyka", "translate": "музика"},
    {"word": "film", "translate": "фільм"},
    {"word": "gra", "translate": "гра"},
    {"word": "sport", "translate": "спорт"},
    {"word": "piłka", "translate": "м'яч"},
    {"word": "pociąg", "translate": "потяг"},
    {"word": "samolot", "translate": "літак"},
    {"word": "łódź", "translate": "човен"},
    {"word": "plaża", "translate": "пляж"},
    {"word": "morze", "translate": "море"},
    {"word": "deszcz", "translate": "дощ"},
    {"word": "śnieg", "translate": "сніг"},
    {"word": "wiatr", "translate": "вітер"},
    {"word": "ogień", "translate": "вогонь"},
    {"word": "ziemia", "translate": "земля"},
    {"word": "niebo", "translate": "небо"},
    {"word": "miłość", "translate": "любов"},
    {"word": "szczęście", "translate": "щастя"},
    {"word": "marzenie", "translate": "мрія"},
    {"word": "nadzieja", "translate": "надія"},
    {"word": "praca", "translate": "робота"},
    {"word": "zawód", "translate": "професія"},
    {"word": "szef", "translate": "начальник"},
    {"word": "spotkanie", "translate": "зустріч"},
    {"word": "podróż", "translate": "подорож"},
    {"word": "bilet", "translate": "квиток"},
    {"word": "hotel", "translate": "готель"},
    {"word": "pokój", "translate": "кімната"},
    {"word": "łóżko", "translate": "ліжко"},
    {"word": "kuchnia", "translate": "кухня"},
    {"word": "łazienka", "translate": "ванна"},
    {"word": "ogród", "translate": "сад"},
    {"word": "farma", "translate": "ферма"},
    {"word": "zwierzę", "translate": "тварина"},
    {"word": "koń", "translate": "кінь"},
    {"word": "krowa", "translate": "корова"},
    {"word": "świnia", "translate": "свиня"},
    {"word": "kurczak", "translate": "курка"},
    {"word": "jajko", "translate": "яйце"},
    {"word": "ser", "translate": "сир"},
    {"word": "owoc", "translate": "фрукт"},
    {"word": "warzywo", "translate": "овоч"},
    {"word": "ziemniak", "translate": "картопля"},
    {"word": "pomidor", "translate": "помідор"},
    {"word": "cebula", "translate": "цибуля"},
    {"word": "pieprz", "translate": "перець"},
    {"word": "piękny", "translate": "гарний"},
]
DATA_FILE = "users.json"
def load_data():

    if not os.path.exists(DATA_FILE):
        return {}

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_data(data):

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


async def speak_word(word, language):

    voices = {
        "english": "en-US-GuyNeural",
        "german": "de-DE-ConradNeural",
        "italian": "it-IT-DiegoNeural",
        "french": "fr-FR-HenriNeural",
        "spanish": "es-ES-AlvaroNeural",
        "polish": "pl-PL-MarekNeural"
    }

    voice = voices.get(language, "en-US-GuyNeural")

    communicate = edge_tts.Communicate(
        text=word,
        voice=voice,
        rate="-20%"
    )

    await communicate.save("word.mp3")
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyboard = [

        [
            InlineKeyboardButton("📚 Учить слова", callback_data="learn")
        ],

        [
            InlineKeyboardButton("🌍 Выбрать язык", callback_data="choose_language")
        ],

        [
            InlineKeyboardButton("👤 Профиль", callback_data="profile"),
            InlineKeyboardButton("🏆 Топ", callback_data="top")
        ]

    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    text = (
        "🎓 Добро пожаловать в Smart Language Bot!\n\n"
        "🌍 Изучай языки легко\n"
        "🔊 Слушай произношение\n"
        "⭐ Получай XP\n"
        "🏆 Соревнуйся с игроками\n\n"
        "👇 Выберите действие:"
    )

    await update.message.reply_text(
        text,
        reply_markup=reply_markup
    
    )
async def choose_language(query):

    keyboard = [

        [InlineKeyboardButton("🇬🇧 Английский", callback_data="lang_english")],

        [InlineKeyboardButton("🇩🇪 Немецкий", callback_data="lang_german")],

        [InlineKeyboardButton("🇮🇹 Итальянский", callback_data="lang_italian")],

        [InlineKeyboardButton("🇫🇷 Французский", callback_data="lang_french")],

        [InlineKeyboardButton("🇪🇸 Испанский", callback_data="lang_spanish")],

        [InlineKeyboardButton("🇵🇱 Польский", callback_data="lang_polish")]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await query.message.reply_text(
        "🌍 Выберите язык:",
        reply_markup=reply_markup
    )

async def profile(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query

    user_id = str(query.from_user.id)

    data = load_data()

    user = data.get(user_id, {})

    xp = user.get("xp", 0)

    correct_answers = user.get("correct_answers", 0)

    text = (
        f"👤 Ваш профіль\n\n"
        f"⭐ XP: {xp}\n"
        f"📚 Правильних відповідей: {correct_answers}"
    )

    await query.message.reply_text(text)


async def send_word(query, context):

    user_id = str(query.from_user.id)

    data = load_data()

    language = data[user_id].get("language", "english")

    if language == "english":
        current_words = english_words

    elif language == "german":
        current_words = german_words

    elif language == "italian":
        current_words = italian_words

    elif language == "french":
        current_words = french_words

    elif language == "spanish":
        current_words = spanish_words

    elif language == "polish":
        current_words = polish_words

    else:
        current_words = english_words

    word = random.choice(current_words)

    context.user_data["current_word"] = word

    correct = word["translate"]

    wrong_answers = []

    for w in current_words:

        if w["translate"] != correct:
            wrong_answers.append(w["translate"])

    random.shuffle(wrong_answers)

    options = wrong_answers[:3]

    options.append(correct)

    random.shuffle(options)

    keyboard = []

    for option in options:

        keyboard.append(
            [InlineKeyboardButton(option, callback_data=f"answer:{option}")]
        )

    reply_markup = InlineKeyboardMarkup(keyboard)

    await speak_word(word["word"], language)

    await query.message.reply_audio(
        audio=open("word.mp3", "rb")
    )

    await query.message.reply_text(
        f"📚 Слово: {word['word']}",
        reply_markup=reply_markup
    )


async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query

    await query.answer()

    if query.data == "top":

        await top_players_callback(query)

    elif query.data == "choose_language":

        await choose_language(query)

    elif query.data.startswith("lang_"):

        language = query.data.replace("lang_", "")

        user_id = str(query.from_user.id)

        data = load_data()

        if user_id not in data:

            data[user_id] = {
                "xp": 0,
                "correct_answers": 0
            }

        data[user_id]["language"] = language

        save_data(data)

        await query.message.reply_text(
            f"✅ Вы выбрали: {language}"
        )

    elif query.data == "learn":

        await send_word(query, context)

    elif query.data == "profile":

        await profile(update, context)

    elif query.data.startswith("answer:"):

        user_answer = query.data.split(":")[1]

        correct = context.user_data["current_word"]["translate"]

        keyboard = [
            [InlineKeyboardButton("➡️ Далее", callback_data="learn")]
        ]

        reply_markup = InlineKeyboardMarkup(keyboard)

        if user_answer == correct:

            user_id = str(query.from_user.id)

            data = load_data()

            if user_id not in data:

                data[user_id] = {
                    "xp": 0,
                    "correct_answers": 0
                }

            data[user_id]["xp"] += 10

            data[user_id]["correct_answers"] += 1

            save_data(data)

            await query.message.reply_text(
                "✅ Правильно! +10 XP",
                reply_markup=reply_markup
            )

        else:

            await query.message.reply_text(
                f"❌ Неправильно!\n\nПравильный ответ: {correct}",
                reply_markup=reply_markup
            )

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

app.add_handler(CallbackQueryHandler(button))



async def top_players(update, context):

    with open("users.json", "r", encoding="utf-8") as f:
        users = json.load(f)

    sorted_users = sorted(
        users.items(),
        key=lambda x: x[1]["xp"],
        reverse=True
    )

    text = "🏆 ТОП игроков:\n\n"

    for i, (user_id, data) in enumerate(sorted_users[:10], start=1):

        xp = data["xp"]

        text += f"{i}. {user_id} — {xp} XP\n"

    await update.message.reply_text(text)

async def top_players_callback(query):

    with open("users.json", "r", encoding="utf-8") as f:
        users = json.load(f)

    sorted_users = sorted(
        users.items(),
        key=lambda x: x[1]["xp"],
        reverse=True
    )

    text = "🏆 ТОП игроков:\n\n"

    for i, (user_id, data) in enumerate(sorted_users[:10], start=1):

        xp = data["xp"]

        text += f"{i}. {user_id} — {xp} XP\n"

    await query.message.reply_text(text)


app.add_handler(CommandHandler("top", top_players))

print("Бот запущен...")

app.run_polling()

