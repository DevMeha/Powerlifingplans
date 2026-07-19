import math

CYKL_PROCENTY = { # Definicje procentowe i powtórzeń dla każdego tygodnia cyklu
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

def generuj_plan_dla_tygodnia(siad_max: float, lawa_max: float, ciag_max: float, tydzien: int, t):
    """
    Generuje plan treningowy dla konkretnego tygodnia cyklu 5/3/1.
    """
    if tydzien not in CYKL_PROCENTY: # Zabezpieczenie przed błędnym numerem tygodnia
        return {"Błąd": "Nieprawidłowy numer tygodnia."}

    tm_siad = oblicz_ciezar_treningowy(siad_max)
    tm_lawa = oblicz_ciezar_treningowy(lawa_max)
    tm_ciag = oblicz_ciezar_treningowy(ciag_max)

    schemat = CYKL_PROCENTY[tydzien]
    procenty = schemat["procenty"]
    powtorzenia = schemat["powtorzenia"]

    # Dodanie bardziej zaawansowanych technik w zależności od tygodnia
    cwiczenie_przysiad = t("exercise_squat_paused") if tydzien == 2 else t("exercise_squat")
    cwiczenie_lawa = t("exercise_bench_paused") if tydzien == 2 else t("exercise_bench")
    cwiczenie_ciag = t("exercise_deadlift_paused") if tydzien == 3 else t("exercise_deadlift")

    plan = {
        t("day_1_title"): {
            cwiczenie_przysiad: [
                f"{zaokraglij_ciezar(tm_siad * p)} kg x {r} powt."
                for p, r in zip(procenty, powtorzenia)
            ],
            # Ćwiczenia akcesoryjne
            t("exercise_bench_light"): [
                f"{zaokraglij_ciezar(tm_lawa * 0.6)} kg x 8 powtórzeń (3 serie)"
            ],
            t("exercise_pullups"): ["4 serie x max powtórzeń"],
            t("exercise_lunges"): ["3 serie po 8-10 powtórzeń na nogę"],
            t("exercise_plank"): ["3 serie x max czas"]
        },
        t("day_2_title"): {
            cwiczenie_lawa: [
                f"{zaokraglij_ciezar(tm_lawa * p)} kg x {r} powt."
                for p, r in zip(procenty, powtorzenia)
            ],
            t("exercise_barbell_row"): ["4 serie po 6-8 powtórzeń"],
            t("exercise_dips"): ["3 serie x max powtórzeń"],
            t("exercise_face_pulls"): ["4 serie po 12-15 powtórzeń"],
            t("exercise_lat_raises"): ["3 serie po 12-15 powtórzeń"]
        },
        t("day_3_title"): {
            cwiczenie_ciag: [
                f"{zaokraglij_ciezar(tm_ciag * p)} kg x {r} powt."
                for p, r in zip(procenty, powtorzenia)
            ],
            t("exercise_rdl"): ["3 serie po 8-12 powtórzeń"],
            t("exercise_hyperextensions"): ["3 serie x max powtórzeń"],
            t("exercise_arm_superseries"): [
                t("arm_ss_1a") + ": 3 serie po 8-10 powtórzeń",
                t("arm_ss_1b") + ": 3 serie po 10-12 powtórzeń"
            ]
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

def generuj_feedback_ai(powtorzenia_cel: int, wykonane_powtorzenia: int, rpe: float, t) -> str:
    """Generuje spersonalizowany feedback na podstawie wyników AMRAP i RPE."""
    # Analiza wyników i generowanie komentarza
    if wykonane_powtorzenia < powtorzenia_cel:
        if rpe >= 9:
            return t("feedback_heavy_day")
        else:
            return t("feedback_missed_goal")

    nadwyzka = wykonane_powtorzenia - powtorzenia_cel

    if nadwyzka >= 5:  # Duży sukces
        if rpe <= 8:
            return t("feedback_huge_success_low_rpe").format(reps=wykonane_powtorzenia, rpe=rpe)
        else:
            return t("feedback_huge_success_high_rpe").format(reps=wykonane_powtorzenia)
    elif nadwyzka >= 2:  # Solidny progres
        if rpe <= 8:
            return t("feedback_solid_progress_low_rpe").format(reps=wykonane_powtorzenia, rpe=rpe)
        else:
            return t("feedback_solid_progress_high_rpe").format(reps=wykonane_powtorzenia)
    else:  # Zgodnie z planem
        if rpe < 9:
            return t("feedback_on_track_low_rpe")
        else:
            return t("feedback_on_track_high_rpe")

def plan_to_html(plan_data: dict, title: str, t) -> str:
    """Generuje estetyczny plik HTML z planem treningowym."""
    html = f"""
    <html>
    <head>
        <title>{title}</title>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; line-height: 1.6; color: #333; max-width: 1000px; margin: 20px auto; padding: 0 15px; }}
            h1, h2 {{ color: #1E88E5; border-bottom: 2px solid #1E88E5; padding-bottom: 5px; }}
            .container {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px; }}
            .day-card {{ border: 1px solid #ddd; border-radius: 8px; padding: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
            .exercise {{ margin-bottom: 15px; }}
            .exercise-name {{ font-weight: bold; font-size: 1.1em; }}
            .sets {{ list-style-type: none; padding-left: 20px; margin-top: 5px; }}
            li {{ margin-bottom: 5px; }}
        </style>
    </head>
    <body>
        <h1>{title}</h1>
        <div class="container">
    """
    for i, (dzien, cwiczenia) in enumerate(plan_data.items()):
        html += f"<div class='day-card'><h2>{dzien}</h2>"
        for cwiczenie, serie in cwiczenia.items():
            html += f"<div class='exercise'><div class='exercise-name'>{cwiczenie}</div><ul class='sets'>"
            for s in serie:
                html += f"<li>- {s}</li>"
            html += "</ul></div>"
        html += "</div>"
    html += "</div></body></html>"
    return html