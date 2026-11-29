import requests

BASE_URL = "http://127.0.0.1:5000"

# Liste de toutes tes routes GET à tester automatiquement
# (Adapte les ID comme 1 ou les dates selon ton jeu de données de test !)
routes_a_tester = [
    ("/", "Accueil"),
    ("/requirements", "Q1: Toutes les exigences"),
    ("/requirements/1", "GET Requirement par ID"),
    ("/requirements/1/tests", "Q2: Tests pour l'exigence 1"),
    ("/requirements/tests-count", "Q3: Nb tests par exigence"),
    ("/requirements/passed-tests", "Q4: Tests passés"),
    ("/requirements/state", "Q5: État global des exigences"),
    ("/campaigns/1/stages-failed", "Q6: Étapes en échec pour campagne 1"),
    ("/tests/dates/2026-09-01/2026-09-30", "Q7: Tests entre deux dates"),
    ("/requirements/nb-test-more-than-3", "Q8: Exigences > 3 tests"),
    ("/campaigns/1", "Q9: Cahier de test campagne 1"),
    ("/campaigns/nr/1", "Q10: Tests non-régression campagne 1"),
    ("/tests/1", "Q11: Historique du test 1"),
    ("/campaigns/1/count-tester", "Q12: Nb testeurs campagne 1"),
    ("/testers/tests-count", "Q13: Nb tests par testeur"),
    ("/campaigns/info", "Q14: Infos détaillées campagnes"),
    ("/requirements/no-fail", "Q15: Exigences sans échec"),
    ("/requirements/sorted-by-ok-tests", "Q16: Exigences triées par tests OK"),
    ("/tests/never-played", "Q17: Tests jamais joués"),
    ("/testers/never-failed", "Q18: Testeurs sans échec"),
    ("/testers/above-average-tests", "Q19: Testeurs au-dessus de la moyenne"),
    ("/tests-sets/1/tests", "Q20: Tests d'un jeu de test 1"),
    ("/requirements/sorted-by-last-test-date", "Q21: Exigences triées par date"),
    ("/requirements/summary", "Q22: Synthèse et classement global"),
    ("/testers", "GET All Testers"),
    ("/tests", "GET All Tests"),
    ("/campaigns", "GET All Campaigns"),
    ("/test-sets", "GET All Test Sets"),
    ("/plans", "GET All Plans"),
]
succes = 0
echecs = 0

for route, description in routes_a_tester:
    url = f"{BASE_URL}{route}"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            print(f"[SUCCÈS] {description} ({route}) -> Status 200")
            succes += 1
        else:
            print(
                f"[ERREUR] {description} ({route}) -> Status {response.status_code}"
            )
            print(f"   Réponse : {response.text}")
            echecs += 1
    except Exception as e:
        print(f"[INJOIGNABLE] {description} ({route}) -> Erreur : {e}")
        echecs += 1

print(
    f"\n--------------------------------------------------"
)
print(f"Bilan : {succes} réussites / {echecs} échecs.")
print(f"--------------------------------------------------")