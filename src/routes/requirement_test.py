from flask import Blueprint, jsonify, request
from psycopg2 import DatabaseError
from data_base import get_db_connection

requirement_tests_bp = Blueprint("requirement_tests", __name__)

# --------------------------------------------------------------------------------------------
# REQUETES CRUD POUR REQUIREMENT_TEST (Table d'association) :

# POST (CREATE - Associer un test à une exigence)
@requirement_tests_bp.route('/requirement-tests', methods=['POST'])
def create_requirement_test():
    """
    CREATE (POST) pour la table requirement_test
    """
    data = request.get_json()

    if not data or "id_test" not in data or "id_requirement" not in data:
        return jsonify({"error": "Missing data (id_test and id_requirement are required)"}), 400

    id_test = data.get("id_test")
    id_requirement = data.get("id_requirement")

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            INSERT INTO requirement_test (id_test, id_requirement)
            VALUES (%s, %s)
            RETURNING id_test, id_requirement;
            """,
            (id_test, id_requirement)
        )

        new_row = cur.fetchone()
        conn.commit()

        new_assoc = {
            "id_test": new_row[0],
            "id_requirement": new_row[1],
        }

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(new_assoc), 201


# GET ALL (Lister toutes les associations)
@requirement_tests_bp.route('/requirement-tests', methods=['GET'])
def get_all_requirement_tests():
    """
    Renvoie toutes les associations (id_test, id_requirement)
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("SELECT id_test, id_requirement FROM requirement_test;")
        res = cur.fetchall()

        assocs = []
        for r in res:
            assocs.append({
                "id_test": r[0],
                "id_requirement": r[1],
            })

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(assocs), 200


# GET (by composite key)
@requirement_tests_bp.route("/requirement-tests/<int:id_test>/<int:id_requirement>", methods=['GET'])
def requirement_test_by_ids(id_test, id_requirement):
    """
    Vérifie et renvoie l'association exacte (id_test, id_requirement)
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT id_test, id_requirement
            FROM requirement_test
            WHERE id_test = %s AND id_requirement = %s;
            """,
            (id_test, id_requirement)
        )

        res = cur.fetchone()

        if not res:
            return jsonify({"error": "Association not found"}), 404

        assoc = {
            "id_test": res[0],
            "id_requirement": res[1],
        }

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(assoc), 200


# DELETE (Dissocier un test d'une exigence)
@requirement_tests_bp.route("/requirement-tests/<int:id_test>/<int:id_requirement>", methods=["DELETE"])
def delete_requirement_test(id_test, id_requirement):
    """
    DELETE pour la table requirement_test
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            DELETE FROM requirement_test
            WHERE id_test = %s AND id_requirement = %s
            RETURNING id_test, id_requirement;
            """,
            (id_test, id_requirement)
        )

        deleted_row = cur.fetchone()

        if not deleted_row:
            return jsonify({"error": "Association not found"}), 404

        conn.commit()

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify({"message": f"Association (Test {id_test}, Requirement {id_requirement}) deleted successfully"}), 200
