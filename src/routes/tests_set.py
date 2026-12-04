
from flask import Blueprint, jsonify, request
from psycopg2 import DatabaseError
from data_base import get_db_connection

tests_set_bp = Blueprint("tests_set", __name__)

# --------------------------------------------------------------------------------------------
# REQUETES CRUD POUR TEST_SET :

# POST (CREATE)
@tests_set_bp.route('/test-sets', methods=['POST'])
def create_test_set():
    """
    CREATE (POST) pour la table test_set
    """
    data = request.get_json()

    if not data or "type_test_set" not in data or "id_campaign" not in data:
        return jsonify({"error": "Missing data (type_test_set and id_campaign are required)"}), 400

    type_test_set = data.get("type_test_set")
    id_campaign = data.get("id_campaign")

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            INSERT INTO test_set (type_test_set, id_campaign)
            VALUES (%s, %s)
            RETURNING id_test_set, type_test_set, id_campaign;
            """,
            (type_test_set, id_campaign)
        )

        new_row = cur.fetchone()
        conn.commit()

        new_test_set = {
            "id_test_set": new_row[0],
            "type_test_set": new_row[1],
            "id_campaign": new_row[2],
        }

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(new_test_set), 201


# GET ALL
@tests_set_bp.route('/test-sets', methods=['GET'])
def get_all_test_sets():
    """
    Renvoie tous les jeux de tests (test_set)
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            "SELECT id_test_set, type_test_set, id_campaign FROM test_set;"
        )
        res = cur.fetchall()

        test_sets = []
        for r in res:
            test_sets.append({
                "id_test_set": r[0],
                "type_test_set": r[1],
                "id_campaign": r[2],
            })

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(test_sets), 200


# GET (by_id)
@tests_set_bp.route("/test-sets/<int:id_ts>", methods=['GET'])
def test_set_by_id(id_ts):
    """
    Renvoie tout pour le jeu de tests d'id = id_ts
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT id_test_set, type_test_set, id_campaign
            FROM test_set
            WHERE id_test_set = %s;
            """,
            (id_ts,)
        )

        res = cur.fetchone()

        if not res:
            return jsonify({"error": "Test set not found"}), 404

        test_set = {
            "id_test_set": res[0],
            "type_test_set": res[1],
            "id_campaign": res[2],
        }

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(test_set), 200


# UPDATE (PUT)
@tests_set_bp.route('/test-sets/<int:id_ts>', methods=['PUT'])
def update_test_set(id_ts):
    """
    UPDATE (PUT) pour la table test_set
    """
    data = request.get_json()

    if not data or "type_test_set" not in data or "id_campaign" not in data:
        return jsonify({"error": "Missing data (type_test_set and id_campaign are required)"}), 400

    type_test_set = data.get("type_test_set")
    id_campaign = data.get("id_campaign")

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            UPDATE test_set
            SET type_test_set = %s, id_campaign = %s
            WHERE id_test_set = %s
            RETURNING id_test_set, type_test_set, id_campaign;
            """,
            (type_test_set, id_campaign, id_ts)
        )

        updated_row = cur.fetchone()

        if not updated_row:
            return jsonify({"error": "Test set not found"}), 404

        conn.commit()

        updated_test_set = {
            "id_test_set": updated_row[0],
            "type_test_set": updated_row[1],
            "id_campaign": updated_row[2],
        }

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(updated_test_set), 200

#PATCH
@tests_set_bp.route("/test-sets/<int:id_ts>",methods=["PATCH"])
def patch_test_set(id_ts):
    """
    PATCH
    """
    data = request.get_json()
    conn = get_db_connection()
    cur = conn.cursor()
    try:
        for key, item in data.items():
            cur.execute(
            f"""
            UPDATE Test_set
                SET {key}  = %s
                WHERE id_test_set = %s;
            """,
            (item, id_ts)
            )
            conn.commit()

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify("reussi"), 200

# DELETE
@tests_set_bp.route("/test-sets/<int:id_ts>", methods=["DELETE"])
def delete_test_set(id_ts):
    """
    DELETE pour la table test_set
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            DELETE FROM test_set
            WHERE id_test_set = %s
            RETURNING id_test_set;
            """,
            (id_ts,)
        )

        deleted_row = cur.fetchone()

        if not deleted_row:
            return jsonify({"error": "Test set not found"}), 404

        conn.commit()

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify({"message": f"Test set {id_ts} deleted successfully"}), 200

#--------------------------------------------------------------------------------------------------------

@tests_set_bp.route("/requests/20/<int:id_ts>", methods=['GET'])
@tests_set_bp.route("/tests-sets/<int:id_ts>/tests", methods=['GET'])
def get_tests_by_test_set(id_ts):
    """
    QUESTION 20
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT t.id_test, t.test_name, t.test_description, t.condition_init, t.id_plan,
            CASE
                WHEN (tp.test_state = 'KO') THEN 'Test echoue'
                WHEN (tp.test_state = 'OK') THEN 'Test passe'
                WHEN (tp.test_state = 'WAITING') THEN 'Test en cours'
            END
            FROM test_passage tp
            JOIN test t ON t.id_test = tp.id_test
            WHERE tp.id_test_set = %s
            """, (id_ts,)
        )

        res = cur.fetchall()

        list_tests = []

        for r in res:
            list_tests.append({
                "id_test": r[0],
                "test_name": r[1],
                "test_description": r[2],
                "condition_init": r[3],
                "id_plan": r[4],
                "test_state": r[5]
            })

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(list_tests), 200

    
