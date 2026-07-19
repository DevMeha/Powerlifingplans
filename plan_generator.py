import math

CYKL_PROCENTY = {
    1: {"procenty": [0.65, 0.75, 0.85], "powtorzenia": ["5", "5", "5+ (AMRAP)"]},
    2: {"procenty": [0.70, 0.80, 0.90], "powtorzenia": ["3", "3", "3+ (AMRAP)"]},
    3: {"procenty": [0.75, 0.85, 0.95], "powtorzenia": ["5", "3", "1+ (AMRAP)"]},
    4: {"procenty": [0.40, 0.50, 0.60], "powtorzenia": ["5", "5", "5"]},  # Deload
}

def oblicz_ciezar_treningowy(maks_1rm: float) -> float:
    """Oblicza 90% ciężaru maksymalnego jako bazę do planu."""
    return maks_1rm * 0.9

def zaokraglij_ciezar(ciezar: float) -> float:
    """Zaokrągla ciężar do najbliższych 2.5 kg, aby pasował do talerzy."""
    return round(ciezar / 2.5) * 2.5

def generuj_plan_dla_tygodnia(siad_max: float, lawa_max: float, ciag_max: float, tydzien: int):
    """
    Generuje plan treningowy dla konkretnego tygodnia cyklu 5/3/1.
    """
    if tydzien not in CYKL_PROCENTY:
        return {"Błąd": "Nieprawidłowy numer tygodnia."}

    tm_siad = oblicz_ciezar_treningowy(siad_max)
    tm_lawa = oblicz_ciezar_treningowy(lawa_max)
    tm_ciag = oblicz_ciezar_treningowy(ciag_max)

    schemat = CYKL_PROCENTY[tydzien]
    procenty = schemat["procenty"]
    powtorzenia = schemat["powtorzenia"]

    plan = {
        "Dzień 1: Przysiad i akcesoria": {
            "Przysiad ze sztangą": [
                f"{zaokraglij_ciezar(tm_siad * p)} kg x {r} powt."
                for p, r in zip(procenty, powtorzenia)
            ],
            "Wyciskanie na ławce (lekko)": [
                f"{zaokraglij_ciezar(tm_lawa * 0.6)} kg x 8 powtórzeń (3 serie)"
            ],
            "Podciąganie na drążku": ["4 serie do upadku mięśniowego"],
            "Zakroki z hantlami": ["3 serie po 10-12 powtórzeń na nogę"]
        },
        "Dzień 2: Wyciskanie na ławce i akcesoria": {
            "Wyciskanie na ławce": [
                f"{zaokraglij_ciezar(tm_lawa * p)} kg x {r} powt."
                for p, r in zip(procenty, powtorzenia)
            ],
            "Dipy (pompki na poręczach)": ["4 serie do upadku mięśniowego (z obciążeniem, jeśli to możliwe)"],
            "Wiosłowanie sztangą": ["4 serie po 8-10 powtórzeń"],
            "Wznosy hantli bokiem": ["3 serie po 12-15 powtórzeń"]
        },
        "Dzień 3: Martwy ciąg i akcesoria na ramiona": {
            "Martwy ciąg": [
                f"{zaokraglij_ciezar(tm_ciag * p)} kg x {r} powt."
                for p, r in zip(procenty, powtorzenia)
            ],
            "Superseria (ramiona)": [
                "1a: Uginanie ramion z gryfem łamanym stojąc: 3 serie po 8-10 powtórzeń",
                "1b: Wyciskanie francuskie hantla oburącz za głowę: 3 serie po 10-12 powtórzeń"
            ],
            "Warkocze (wyprosty ramion z linką wyciągu górnego)": ["3 serie po 12-15 powtórzeń (na dobicie tricepsa)"]
        }
    }
    return plan

def oblicz_nowy_1rm(ciezar: float, powtorzenia: int) -> float:
    """Oblicza szacowany nowy 1RM na podstawie formuły Epleya."""
    if powtorzenia <= 0:
        return ciezar
    if powtorzenia == 1:
        return ciezar
    return ciezar * (1 + powtorzenia / 30)

def generuj_feedback_ai(powtorzenia_cel: int, wykonane_powtorzenia: int, rpe: float) -> str:
    """Generuje spersonalizowany feedback na podstawie wyników AMRAP i RPE."""
    if wykonane_powtorzenia < powtorzenia_cel:
        if rpe >= 9:
            return "Ciężki dzień, zdarza się każdemu. Ważne, że trening został zrobiony. Skup się na regeneracji, a następnym razem będzie lepiej!"
        else:
            return "Trochę zabrakło do celu, ale nie przejmuj się. Czasem gorszy dzień to norma. Słuchaj swojego ciała."

    nadwyzka = wykonane_powtorzenia - powtorzenia_cel

    if nadwyzka >= 5:  # Duży sukces
        if rpe <= 8:
            return f"Niesamowita robota! {wykonane_powtorzenia} powtórzeń przy RPE {rpe} to fenomenalny wynik. Jesteś w ogniu! Spodziewaj się dużego skoku siły."
        else:
            return f"Zmiażdżyłeś ten cel! {wykonane_powtorzenia} powtórzeń to świetny wynik. Widać, że ciężko pracujesz. Tak trzymać!"
    elif nadwyzka >= 2:  # Solidny progres
        if rpe <= 8:
            return f"Świetny progres! {wykonane_powtorzenia} powtórzeń przy RPE {rpe} pokazuje, że masz jeszcze spory zapas mocy. Idziesz w dobrym kierunku."
        else:
            return f"Dobra, solidna robota! {wykonane_powtorzenia} powtórzeń to dokładnie to, o co chodzi. Progres jest stabilny."
    else:  # Zgodnie z planem
        if rpe < 9:
            return "Cel osiągnięty z zapasem. Bardzo dobrze. Technika i kontrola są kluczowe, a Ty to masz."
        else:
            return "Cel osiągnięty, walka była do końca. To właśnie te serie budują charakter i siłę. Super!"