import requests
import json

BASE_URL = "http://127.0.0.1:5000"

def request_test(url, description):
    url=f"{BASE_URL}/{url}"
    try:
        r = requests.get(url,)
        if r.status_code == 200:
            print(f"[GET] {description} ({url})")
            data = r.json()
            print(f"DATA :\n     {json.dumps(data, indent=4)}")

            return True

        else :
            print(f"[GET] Erreur status : {r.status_code}")
            print(f"    Message : {r.text}")

            return False

    except Exception as e:
        print(f"[GET] Erreur : {str(e)}")
        return False

REQUETES_QUESTIONS = {
    "q1": ("/requirements", "Q1: Toutes les exigences"),
    "q2": ("/requirements/1/tests", "Q2: Tests pour l'exigence 1"),
    "q3": ("/requirements/tests-count", "Q3: Nb tests par exigence"),
    "q4": ("/requirements/passed-tests", "Q4: Résultats des tests passés"),
    "q5": ("/requirements/state", "Q5: État global des exigences"),
    "q6": ("/campaigns/1/stages-failed", "Q6: Étapes en échec (Campagne 1)"),
    "q7": ("/tests/dates/2026-12-01/2027-12-01", "Q7: Tests entre deux dates"),
    "q8": ("/requirements/nb-test-more-than-3", "Q8: Exigences > 3 tests"),
    "q9": ("/campaigns/1/test-books", "Q9: Cahier de test (Campagne 1)"),
    "q10": ("/campaigns/nr/2", "Q10: Tests non-régression (Campagne 1)"),
    "q11": ("/tests/history/1", "Q11: Historique du test 1"),
    "q12": ("/campaigns/1/count-tester", "Q12: Nombre de testeurs (Campagne 1)"),
    "q13": ("/testers/tests-count", "Q13: Nb tests par testeur"),
    "q14": ("/campaigns/info", "Q14: Infos détaillées campagnes"),
    "q15": ("/requirements/no-fail", "Q15: Exigences sans échec"),
    "q16": ("/requirements/sorted-by-ok-tests", "Q16: Exigences triées par tests OK"),
    "q17": ("/tests/never-played", "Q17: Tests jamais joués"),
    "q18": ("/testers/never-failed", "Q18: Testeurs sans échec"),
    "q19": ("/testers/above-average-tests", "Q19: Testeurs > moyenne de tests"),
    "q20": ("/tests-sets/2/tests", "Q20: Tests d'un jeu de test 1"),
    "q21": ("/requirements/sorted-by-last-test-date", "Q21: Exigences triées par date"),
    "q22": ("/requirements/summary", "Q22: Synthèse et classement global"),
}

if __name__=="__main__":
    inp = ""
    ok = 0
    ko = 0
    ko_list = []
    while inp != "q":
        inp = input("Veuillez choisir une question (q1, q2, ..., q22) ou 'all' pour tout afficher:\n").lower()
        if inp == "all":
            for key, (url, desc) in REQUETES_QUESTIONS.items():
                if request_test(url, desc):
                    ok += 1
                else:
                    ko_list.append((url, desc))
                    ko += 1
            print(f"OK : {ok} | KO : {ko}")
            if ko :
                print(ko_list)
        elif inp == "q":
            break

        elif inp in REQUETES_QUESTIONS:
            url, desc = REQUETES_QUESTIONS[inp]
            request_test(url, desc)
         
        else : 
            print(f"Erreur : choix invalide")
