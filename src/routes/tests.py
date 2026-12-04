from flask import Blueprint, jsonify, request
from psycopg2 import DatabaseError
from data_base import get_db_connection

tests_bp = Blueprint("tests", __name__)

# --------------------------------------------------------------------------------------------
# REQUETES CRUD POUR TEST :

# POST (CREATE)
@tests_bp.route('/tests', methods=['POST'])
def create_test():
    """
    CREATE (POST) pour la table test
    """
    data = request.get_json()

    if not data or "test_name" not in data or "id_plan" not in data:
        return jsonify({"error": "Missing data (test_name and id_plan are required)"}), 400

    test_name = data.get("test_name")
    test_desc = data.get("test_description")
    init_cond = data.get("condition_init")
    id_plan = data.get("id_plan")

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            INSERT INTO test (test_name, test_description, condition_init, id_plan)
            VALUES (%s, %s, %s, %s)
            RETURNING id_test, test_name, test_description, condition_init, id_plan;
            """,
            (test_name, test_desc, init_cond, id_plan)
        )

        new_row = cur.fetchone()
        conn.commit()

        new_test = {
            "id_test": new_row[0],
            "test_name": new_row[1],
            "test_description": new_row[2],
            "condition_init": new_row[3],
            "id_plan": new_row[4],
        }

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(new_test), 201


# GET ALL
@tests_bp.route('/tests', methods=['GET'])
def get_all_tests():
    """
    Renvoie tous les tests
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            "SELECT id_test, test_name, test_description, condition_init, id_plan FROM test;"
        )
        res = cur.fetchall()

        tests = []
        for r in res:
            tests.append({
                "id_test": r[0],
                "test_name": r[1],
                "test_description": r[2],
                "condition_init": r[3],
                "id_plan": r[4],
            })

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(tests), 200


# GET (by_id)
@tests_bp.route("/tests/<int:id_t>", methods=['GET'])
def test_by_id(id_t):
    """
    Renvoie tout pour le test d'id = id_t
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT id_test, test_name, test_description, condition_init, id_plan
            FROM test
            WHERE id_test = %s;
            """,
            (id_t,)
        )

        res = cur.fetchone()

        if not res:
            return jsonify({"error": "Test not found"}), 404

        test = {
            "id_test": res[0],
            "test_name": res[1],
            "test_description": res[2],
            "condition_init": res[3],
            "id_plan": res[4],
        }

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(test), 200


# UPDATE (PUT)
@tests_bp.route('/tests/<int:id_t>', methods=['PUT'])
def update_test(id_t):
    """
    UPDATE (PUT) pour la table test
    """
    data = request.get_json()

    if not data or "test_name" not in data or "id_plan" not in data:
        return jsonify({"error": "Missing data (test_name and id_plan are required)"}), 400

    test_name = data.get("test_name")
    test_desc = data.get("test_description")
    init_cond = data.get("condition_init")
    id_plan = data.get("id_plan")

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            UPDATE test
            SET test_name = %s, test_description = %s, condition_init = %s, id_plan = %s
            WHERE id_test = %s
            RETURNING id_test, test_name, test_description, condition_init, id_plan;
            """,
            (test_name, test_desc, init_cond, id_plan, id_t)
        )

        updated_row = cur.fetchone()

        if not updated_row:
            return jsonify({"error": "Test not found"}), 404

        conn.commit()

        updated_test = {
            "id_test": updated_row[0],
            "test_name": updated_row[1],
            "test_description": updated_row[2],
            "condition_init": updated_row[3],
            "id_plan": updated_row[4],
        }

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(updated_test), 200


#PATCH
@tests_bp.route("/tests/<int:id_t>",methods=["PATCH"])
def patch_test(id_t):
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
            UPDATE Test
                SET {key}  = %s
                WHERE id_test = %s;
            """,
            (item, id_t)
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
@tests_bp.route("/tests/<int:id_t>", methods=["DELETE"])
def delete_test(id_t):
    """
    DELETE pour la table test
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            DELETE FROM test
            WHERE id_test = %s
            RETURNING id_test;
            """,
            (id_t,)
        )

        deleted_row = cur.fetchone()

        if not deleted_row:
            return jsonify({"error": "Test not found"}), 404

        conn.commit()

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify({"message": f"Test {id_t} deleted successfully"}), 200

#----------------------------------------------------------------


@tests_bp.route("/requests/7/<date1>/<date2>", methods=['GET'])
@tests_bp.route("/tests/dates/<date1>/<date2>", methods=['GET'])
def test_in_date(date1, date2):
    """
    REQUETE QUESTION 7
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
        SELECT t.id_test, t.test_name, tp.id_tester, tp.test_state
        FROM Test AS t
        JOIN test_passage AS tp ON tp.id_test = t.id_test
        WHERE tp.test_passage_at BETWEEN %s AND %s
        ORDER BY tp.id_test;
            """, (date1, date2))
        res = cur.fetchall()

        test = []
        for r in res:
            test.append({
                "id_test": r[0],
                "test_name": r[1],
                "id_tester": r[2],
                "test_state": r[3]
            })

        return jsonify(test), 200

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

@tests_bp.route("/requests/11/<int:id_t>", methods=['GET'])      
@tests_bp.route("/tests/history/<int:id_t>", methods=['GET'])
def all_state_test(id_t):
    """
    REQUETE QUESTION 11 
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
            SELECT t.id_test,
                t.test_name,
                tp.id_test_passage,
                tp.test_state,
                tp.test_passage_at
            FROM Test AS t,
                Test_passage AS tp
            WHERE t.id_test = tp.id_test
            AND t.id_test = %s;

            """, (id_t,))
        
        res = cur.fetchall()
        resultat_test = []

        for r in res:
            resultat_test.append(
                {
                "id_test": r[0],
                "test_name": r[1],
                "id_test_passage": r[2],
                "test_state": r[3],
                "test_passage_at": r[4],
                }
            )

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(resultat_test), 200

@tests_bp.route("/requests/17", methods=['GET'])
@tests_bp.route("/tests/never-played", methods=["GET"])
def never_play():
    """
    REQUETE QUESTION 17 : Lister les tests qui n'ont jamais été passés
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
            SELECT t.*
            FROM Test AS t
            WHERE NOT EXISTS (
                SELECT *
                FROM Test_passage AS tp
                WHERE tp.id_test = t.id_test
            );
        """)

        res = cur.fetchall()
        no_play = []
        for r in res:
            no_play.append(
                {
                    "id_test": r[0],
                    "test_name": r[1],
                    "test_description": r[2],
                    "condition_init": r[3],
                    "id_plan": r[4],
                }
            )

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(no_play), 200

