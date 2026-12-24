# Uzasadnienie doboru struktur danych:
# - Lista (list): przechowuje kolekcję wszystkich zasobów, ponieważ jej rozmiar może się zmieniać
#   i łatwo po niej iterować oraz tworzyć przefiltrowane kopie.
# - Słownik (dict): opisuje pojedynczy zasób za pomocą nazwanych kluczy ("tytul", "rok", "tagi").
# - Zbiór (set): przechowuje tagi każdego zasobu, dzięki czemu tagi nie powtarzają się
#   i można szybko sprawdzać przynależność oraz części wspólne.


def get_initial_catalog():
    return [
        {"tytul": "Solaris", "rok": 1961, "tagi": {"SF", "klasyka"}},
        {"tytul": "Diuna", "rok": 1965, "tagi": {"SF", "przygoda"}},
        {"tytul": "Lalka", "rok": 1890, "tagi": {"klasyka", "obyczajowa"}},
        {"tytul": "Wiedźmin", "rok": 1993, "tagi": {"fantasy", "przygoda"}},
        {"tytul": "Matrix", "rok": 1999, "tagi": {"SF", "akcja"}},
        {"tytul": "Hobbit", "rok": 1937, "tagi": {"fantasy", "klasyka", "przygoda"}},
    ]


def show_catalog(catalog):
    if not catalog:
        print("\nKatalog jest pusty.")
        return

    print("\n=== KATALOG ZASOBÓW ===")
    for idx, item in enumerate(catalog, start=1):
        tags_str = ", ".join(sorted(item["tagi"])) if item["tagi"] else "brak"
        print(f"{idx}. {item['tytul']} ({item['rok']}) | tagi: {tags_str}")


def all_tags(catalog):
    unique_tags = set()
    for item in catalog:
        unique_tags.update(item["tagi"])
    return unique_tags


def search_by_title_or_year(catalog, query):
    q = query.strip().lower()
    if q.isdigit():
        year = int(q)
        return [item for item in catalog if item["rok"] == year]
    return [item for item in catalog if q in item["tytul"].lower()]


def find_by_tag(catalog, tag):
    tag_lower = tag.strip().lower()
    return [
        item for item in catalog
        if any(t.lower() == tag_lower for t in item["tagi"])
    ]


def find_by_two_tags(catalog, tag1, tag2):
    t1 = tag1.strip().lower()
    t2 = tag2.strip().lower()
    return [
        item for item in catalog
        if any(t.lower() == t1 for t in item["tagi"])
        and any(t.lower() == t2 for t in item["tagi"])
    ]


def filter_by_min_year(catalog, min_year):
    # Zwraca nową listę bez modyfikacji oryginalnego katalogu
    return [item for item in catalog if item["rok"] >= min_year]