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
    if not q:
        return []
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
    # Tworzy nową listę bez naruszania oryginalnego katalogu
    return [item for item in catalog if item["rok"] >= min_year]


def demo_mutability():
    print("\n=== DEMONSTRACJA MUTOWALNOŚCI I KOPII ===")
    oryginal = ["Solaris", "Diuna"]
    alias = oryginal
    kopia = oryginal.copy()
    alias.append("Lalka")

    print("oryginal:", oryginal)
    print("kopia:", kopia)
    print("oryginal is alias:", oryginal is alias)
    print("oryginal == kopia:", oryginal == kopia)

    # Wyjaśnienie wyników:
    # 1. Zmienne 'oryginal' oraz 'alias' wskazują na ten sam obiekt w pamięci (dlatego 'is' zwraca True).
    #    Zmiana wykonana przez alias.append("Lalka") modyfikuje również listę 'oryginal'.
    # 2. Zmienna 'kopia' powstała przez .copy(), więc jest osobną listą w pamięci.
    #    Ma ona tylko 2 elementy, podczas gdy 'oryginal' ma 3 elementy – dlatego 'oryginal == kopia' zwraca False.


def main():
    zasoby = get_initial_catalog()

    while True:
        print("\n--- ANALIZA KATALOGU ZASOBÓW ---")
        print("1. Wyświetl cały katalog")
        print("2. Wyszukaj po tytule lub roku")
        print("3. Wyświetl wszystkie unikalne tagi")
        print("4. Znajdź zasoby po jednym tagu")
        print("5. Znajdź zasoby wspólne dla dwóch tagów")
        print("6. Filtruj od podanego roku (nowa lista bez zmiany oryginału)")
        print("7. Demonstracja aliasu i kopii listy (is vs ==)")
        print("8. Testy przypadków brzegowych (1 element i pusty katalog)")
        print("0. Zakończ")

        choice = input("Wybierz opcję: ").strip()

        if choice == "1":
            show_catalog(zasoby)
        elif choice == "2":
            q = input("Podaj fragment tytułu lub rok wydania: ")
            wyniki = search_by_title_or_year(zasoby, q)
            if wyniki:
                show_catalog(wyniki)
            else:
                print("Brak zasobów spełniających kryterium.")
        elif choice == "3":
            tags = all_tags(zasoby)
            print(f"\nUnikalne tagi ({len(tags)}): {', '.join(sorted(tags)) if tags else 'brak'}")
        elif choice == "4":
            t = input("Podaj tag: ")
            wyniki = find_by_tag(zasoby, t)
            if wyniki:
                show_catalog(wyniki)
            else:
                print(f"Nie znaleziono zasobów z tagiem '{t.strip()}'.")
        elif choice == "5":
            t1 = input("Podaj pierwszy tag: ")
            t2 = input("Podaj drugi tag: ")
            wyniki = find_by_two_tags(zasoby, t1, t2)
            if wyniki:
                show_catalog(wyniki)
            else:
                print(f"Brak zasobów wspólnych dla tagów '{t1.strip()}' oraz '{t2.strip()}'.")
        elif choice == "6":
            raw_year = input("Podaj minimalny rok wydania (np. 1965): ").strip()
            if not raw_year.isdigit():
                print("Błąd: Rok musi być liczbą całkowitą.")
                continue
            przefiltrowane = filter_by_min_year(zasoby, int(raw_year))
            print(f"\nWynik filtrowania (liczba elementów: {len(przefiltrowane)}):")
            show_catalog(przefiltrowane)
            print(f"Liczba elementów w oryginalnym katalogu (bez zmian): {len(zasoby)}")
        elif choice == "7":
            demo_mutability()
        elif choice == "8":
            print("\n--- TEST: Katalog 1-elementowy ---")
            jeden = [{"tytul": "Solaris", "rok": 1961, "tagi": {"SF", "klasyka"}}]
            show_catalog(jeden)
            print("Unikalne tagi:", all_tags(jeden))

            print("\n--- TEST: Pusty katalog ---")
            pusty = []
            show_catalog(pusty)
            print("Unikalne tagi:", all_tags(pusty))
        elif choice == "0":
            print("Zakończono program.")
            break
        else:
            print("Błąd: Nieznana opcja menu. Wybierz liczbę od 0 do 8.")


if __name__ == "__main__":
    main()