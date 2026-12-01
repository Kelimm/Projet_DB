import requests

BASE_URL = "http://127.0.0.1:5000"

patch_tests = [
    # 1. Requirement
    (
        "Requirement",
        f"{BASE_URL}/requirements/2",
        {"requirement_description": "Description mise à jour"},
    ),
    # 2. Plan
    (
        "Plan",
        f"{BASE_URL}/plans/1",
        {"plan_name": "Plan de recette v2"},
    ),
    # 3. Test
    (
        "Test",
        f"{BASE_URL}/tests/1",
        {"test_description": "Vérification connexion", "initial_condition": "Utilisateur déconnecté"},
    ),
    # 4. Requirement_test (clé composite : id_test / id_requirement)
    (
        "Requirement_test",
        f"{BASE_URL}/requirement-tests/1/2",
        {"id_requirement": 3},
    ),
    # 5. Stage
    (
        "Stage",
        f"{BASE_URL}/stages/1",
        {"stage_description": "Cliquer sur valider", "expectation": "Redirection vers /home"},
    ),
    # 6. Campaign
    (
        "Campaign",
        f"{BASE_URL}/campaigns/1",
        {"software_version": "1.2.0", "end_at": "2026-12-15"},
    ),
    # 7. Test_set (DOMAIN Test_set_type : 'Non_regression' | 'Functional')
    (
        "Test_set",
        f"{BASE_URL}/test-sets/1",
        {"type_test_set": "Non_regression"},
    ),
    # 8. Tester
    (
        "Tester",
        f"{BASE_URL}/testers/1",
        {"tester_name": "Tonin Pacher"},
    ),
    # 9. Test_passage (DOMAIN Type_state : 'OK' | 'KO' | 'WAITING')
    (
        "Test_passage",
        f"{BASE_URL}/test-passages/1",
        {"test_state": "OK", "id_tester": 1},
    ),
    # 10. Stage_passage (DOMAIN Type_state : 'OK' | 'KO' | 'WAITING')
    (
        "Stage_passage",
        f"{BASE_URL}/stage-passages/1",
        {"state_stage": "OK", "commentary": "Étape validée sans erreur"},
    ),
]

for table_name, url, payload in patch_tests:
    print(f"--- PATCH {table_name} ({url}) ---")
    res = requests.patch(url, json=payload)
    if res.status_code == 200:
        print("Succès :", res.json())
    else:
        print(f"Erreur ({res.status_code}) :", res.text)