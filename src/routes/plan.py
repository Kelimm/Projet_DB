from flask import Blueprint, jsonify, request
from psycopg2 import DatabaseError
from data_base import get_db_connection

plans_bp = Blueprint("plans", __name__)

# --------------------------------------------------------------------------------------------
# REQUETES CRUD POUR PLAN :

# POST (CREATE)
@plans_bp.route('/plans', methods=['POST'])
def create_plan():
    """
    CREATE (POST) pour la table plan
    """
    data = request.get_json()

    if not data or "plan_name" not in data:
        return jsonify({"error": "Missing data (plan_name is required)"}), 400

    plan_name = data.get("plan_name")

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            INSERT INTO plan (plan_name)
            VALUES (%s)
            RETURNING id_plan, plan_name;
            """,
            (plan_name,)
        )

        new_row = cur.fetchone()
        conn.commit()

        new_plan = {
            "id_plan": new_row[0],
            "plan_name": new_row[1],
        }

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(new_plan), 201


# GET ALL
@plans_bp.route('/plans', methods=['GET'])
def get_all_plans():
    """
    Renvoie tous les plans de test
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("SELECT id_plan, plan_name FROM plan;")
        res = cur.fetchall()

        plans = []
        for r in res:
            plans.append({
                "id_plan": r[0],
                "plan_name": r[1],
            })

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(plans), 200


# GET (by_id)
@plans_bp.route("/plans/<int:id_p>", methods=['GET'])
def plan_by_id(id_p):
    """
    Renvoie tout pour le plan d'id = id_p
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT id_plan, plan_name
            FROM plan
            WHERE id_plan = %s;
            """,
            (id_p,)
        )

        res = cur.fetchone()

        if not res:
            return jsonify({"error": "Plan not found"}), 404

        plan = {
            "id_plan": res[0],
            "plan_name": res[1],
        }

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(plan), 200


# UPDATE (PUT)
@plans_bp.route('/plans/<int:id_p>', methods=['PUT'])
def update_plan(id_p):
    """
    UPDATE (PUT) pour la table plan
    """
    data = request.get_json()

    if not data or "plan_name" not in data:
        return jsonify({"error": "Missing data (plan_name is required)"}), 400

    plan_name = data.get("plan_name")

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            UPDATE plan
            SET plan_name = %s
            WHERE id_plan = %s
            RETURNING id_plan, plan_name;
            """,
            (plan_name, id_p)
        )

        updated_row = cur.fetchone()

        if not updated_row:
            return jsonify({"error": "Plan not found"}), 404

        conn.commit()

        updated_plan = {
            "id_plan": updated_row[0],
            "plan_name": updated_row[1],
        }

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(updated_plan), 200


#PATCH
@plans_bp.route("/plans/<int:id_p>",methods=["PATCH"])
def patch_plan(id_p):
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
            UPDATE Plan
                SET {key}  = %s
                WHERE id_plan = %s;
            """,
            (item, id_p)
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
@plans_bp.route("/plans/<int:id_p>", methods=["DELETE"])
def delete_plan(id_p):
    """
    DELETE pour la table plan
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            DELETE FROM plan
            WHERE id_plan = %s
            RETURNING id_plan;
            """,
            (id_p,)
        )

        deleted_row = cur.fetchone()

        if not deleted_row:
            return jsonify({"error": "Plan not found"}), 404

        conn.commit()

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify({"message": f"Plan {id_p} deleted successfully"}), 200
