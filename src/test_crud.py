import requests

BASE_URL = "http://127.0.0.1:5000"


def tester_crud_table(nom_table, endpoint, payload_post, payload_put):
    print(f"\n--- Test du CRUD pour : {nom_table} ({endpoint}) ---")

    # 1. CREATE (POST)
    try:
        res = requests.post(f"{BASE_URL}{endpoint}", json=payload_post)
        if res.status_code == 201:
            data_creee = res.json()
            id_key = [k for k in data_creee.keys() if k.startswith("id_")][0]
            item_id = data_creee[id_key]
            print(f"  [POST] OK (ID genere : {item_id})")
        else:
            print(f"  [POST ECHEC] Status {res.status_code} : {res.text}")
            return
    except Exception as e:
        print(f"  [POST ERREUR] {e}")
        return

    # 2. READ ONE (GET by ID)
    try:
        res = requests.get(f"{BASE_URL}{endpoint}/{item_id}")
        if res.status_code == 200:
            print(f"  [GET par ID] OK")
        else:
            print(f"  [GET ECHEC] Status {res.status_code} : {res.text}")
    except Exception as e:
        print(f"  [GET ERREUR] {e}")

    # 3. UPDATE (PUT)
    try:
        res = requests.put(f"{BASE_URL}{endpoint}/{item_id}", json=payload_put)
        if res.status_code == 200:
            print(f"  [PUT] OK")
        else:
            print(f"  [PUT ECHEC] Status {res.status_code} : {res.text}")
    except Exception as e:
        print(f"  [PUT ERREUR] {e}")

    # 4. DELETE (DELETE)
    try:
        res = requests.delete(f"{BASE_URL}{endpoint}/{item_id}")
        if res.status_code == 200:
            print(f"  [DELETE] OK")
        else:
            print(f"  [DELETE ECHEC] Status {res.status_code} : {res.text}")
    except Exception as e:
        print(f"  [DELETE ERREUR] {e}")


# ==========================================
# LANCEMENT DES TESTS CRUD SUR VOS TABLES
# ==========================================
if __name__ == "__main__":
    print("Lancement des tests CRUD automatiques...\n")

    # 1. Exigences (Requirements)
    tester_crud_table(
        "Requirement",
        "/requirements",
        {
            "requirement_name": "REQ-CRUD-TEST",
            "requirement_description": "Test automatique",
        },
        {
            "requirement_name": "REQ-CRUD-UPDATED",
            "requirement_description": "Mis a jour",
        },
    )

    # 2. Testeurs (Testers)
    tester_crud_table(
        "Tester",
        "/testers",
        {"tester_name": "Jean Testeur"},
        {"tester_name": "Jean Modifie"},
    )

    # 3. Plans (Plans)
    tester_crud_table(
        "Plan",
        "/plans",
        {"plan_name": "Plan Test"},
        {"plan_name": "Plan Modifie"},
    )

    # 4. Campagnes (Campaigns)
    tester_crud_table(
        "Campaign",
        "/campaigns",
        {
            "campaign_name": "Campagne Test",
            "software_version": 100,
            "start_at": "2026-12-01",
        },
        {
            "campaign_name": "Campagne Modifiee",
            "software_version": 110,
            "start_at": "2026-12-01",
        },
    )

    # 5. Jeux de tests (Test Sets)
    tester_crud_table(
        "Test Set",
        "/test-sets",
        {"type_test_set": "Functional", "id_campaign": 1},
        {"type_test_set": "Non_regression", "id_campaign": 1},
    )

    # 6. Tests (Tests)
    tester_crud_table(
        "Test",
        "/tests",
        {
            "test_name": "TST_AUTO",
            "test_description": "Desc",
            "initial_condition": "Init",
            "id_plan": 1,
        },
        {
            "test_name": "TST_UPDATED",
            "test_description": "Desc Up",
            "initial_condition": "Init Up",
            "id_plan": 1,
        },
    )

    print("\nFin des tests CRUD !")