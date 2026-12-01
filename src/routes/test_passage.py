from flask import Blueprint, jsonify, request
from psycopg2 import DatabaseError
from data_base import get_db_connection

test_passages_bp = Blueprint("test_passages", __name__)

# --------------------------------------------------------------------------------------------
# REQUETES CRUD POUR TEST_PASSAGE :

# POST (CREATE)
@test_passages_bp.route('/test-passages', methods=['POST'])
def create_test_passage():
    """
    CREATE (POST) pour la table test_passage
    """
    data = request.get_json()

    if not data or "id_test_set" not in data or "id_test" not in data:
        return jsonify({"error": "Missing data (id_test_set and id_test are required)"}), 400

    test_passage_at = data.get("test_passage_at")  # Peut être None
    test_state = data.get("test_state", "WAITING")
    id_test_set = data.get("id_test_set")
    id_tester = data.get("id_tester")  # Peut être None (ON DELETE SET NULL)
    id_test = data.get("id_test")

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            INSERT INTO test_passage (test_passage_at, test_state, id_test_set, id_tester, id_test)
            VALUES (%s, %s, %s, %s, %s)
            RETURNING id_test_passage, test_passage_at, test_state, id_test_set, id_tester, id_test;
            """,
            (test_passage_at, test_state, id_test_set, id_tester, id_test)
        )

        new_row = cur.fetchone()
        conn.commit()

        new_test_passage = {
            "id_test_passage": new_row[0],
            "test_passage_at": str(new_row[1]) if new_row[1] else None,
            "test_state": new_row[2],
            "id_test_set": new_row[3],
            "id_tester": new_row[4],
            "id_test": new_row[5],
        }

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(new_test_passage), 201


# GET ALL
@test_passages_bp.route('/test-passages', methods=['GET'])
def get_all_test_passages():
    """
    Renvoie tous les passages de tests (test_passage)
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT id_test_passage, test_passage_at, test_state, id_test_set, id_tester, id_test
            FROM test_passage;
            """
        )
        res = cur.fetchall()

        test_passages = []
        for r in res:
            test_passages.append({
                "id_test_passage": r[0],
                "test_passage_at": str(r[1]) if r[1] else None,
                "test_state": r[2],
                "id_test_set": r[3],
                "id_tester": r[4],
                "id_test": r[5],
            })

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(test_passages), 200


# GET (by_id)
@test_passages_bp.route("/test-passages/<int:id_tp>", methods=['GET'])
def test_passage_by_id(id_tp):
    """
    Renvoie tout pour le passage de test d'id = id_tp
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT id_test_passage, test_passage_at, test_state, id_test_set, id_tester, id_test
            FROM test_passage
            WHERE id_test_passage = %s;
            """,
            (id_tp,)
        )

        res = cur.fetchone()

        if not res:
            return jsonify({"error": "Test passage not found"}), 404

        test_passage = {
            "id_test_passage": res[0],
            "test_passage_at": str(res[1]) if res[1] else None,
            "test_state": res[2],
            "id_test_set": res[3],
            "id_tester": res[4],
            "id_test": res[5],
        }

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(test_passage), 200


# UPDATE (PUT)
@test_passages_bp.route('/test-passages/<int:id_tp>', methods=['PUT'])
def update_test_passage(id_tp):
    """
    UPDATE (PUT) pour la table test_passage
    """
    data = request.get_json()

    if not data or "test_state" not in data or "id_test_set" not in data or "id_test" not in data:
        return jsonify({"error": "Missing data (test_state, id_test_set and id_test are required)"}), 400

    test_passage_at = data.get("test_passage_at")
    test_state = data.get("test_state")
    id_test_set = data.get("id_test_set")
    id_tester = data.get("id_tester")
    id_test = data.get("id_test")

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            UPDATE test_passage
            SET test_passage_at = %s, test_state = %s, id_test_set = %s, id_tester = %s, id_test = %s
            WHERE id_test_passage = %s
            RETURNING id_test_passage, test_passage_at, test_state, id_test_set, id_tester, id_test;
            """,
            (test_passage_at, test_state, id_test_set, id_tester, id_test, id_tp)
        )

        updated_row = cur.fetchone()

        if not updated_row:
            return jsonify({"error": "Test passage not found"}), 404

        conn.commit()

        updated_test_passage = {
            "id_test_passage": updated_row[0],
            "test_passage_at": str(updated_row[1]) if updated_row[1] else None,
            "test_state": updated_row[2],
            "id_test_set": updated_row[3],
            "id_tester": updated_row[4],
            "id_test": updated_row[5],
        }

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(updated_test_passage), 200

#PATCH
@test_passages_bp.route("/test-passages/<int:id_tp>",methods=["PATCH"])
def patch_passage_test(id_tp):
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
            UPDATE Test_passage
                SET {key}  = %s
                WHERE id_test_passage = %s;
            """,
            (item, id_tp)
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
@test_passages_bp.route("/test-passages/<int:id_tp>", methods=["DELETE"])
def delete_test_passage(id_tp):
    """
    DELETE pour la table test_passage
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            DELETE FROM test_passage
            WHERE id_test_passage = %s
            RETURNING id_test_passage;
            """,
            (id_tp,)
        )

        deleted_row = cur.fetchone()

        if not deleted_row:
            return jsonify({"error": "Test passage not found"}), 404

        conn.commit()

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify({"message": f"Test passage {id_tp} deleted successfully"}), 200
