# from database.db import get_conn
#
# class User_Info:
#     def search_user(self, data):
#         try:
#             conn = get_conn()
#             cur = conn.cursor()
#             cur.execute("SELECT * FROM users WHERE id = %s", (data.id,))
#             row = cur.fetchone()  # fetchone since we expect only one match
#
#             if not row:
#                 return None  # No user found
#
#             user_data = [{
#                 "id": row[0],
#                 "first_name": row[1],
#                 "last_name": row[2],
#                 "email": row[3],
#                 "age": row[4],
#                 "gender": row[5],
#                 "state": row[6],
#                 "street_address": row[7],
#                 "postal_code": row[8],
#                 "city": row[9],
#                 "country": row[10],
#                 "latitude": row[11],
#                 "longitude": row[12],
#                 "traffic_source": row[13],
#                 "created_at": row[14],
#             }
#                 for i in row
#       ]
#             return user_data
#
#         except Exception as e:
#             print(f"Error in search_user: {e}")
#             return None
#
#
from database.db import get_conn

class User_Info:
    def search_user(self, user_id):
        try:
            conn = get_conn()
            cur = conn.cursor()
            cur.execute("SELECT * FROM users WHERE id = %s", (user_id,))
            row = cur.fetchone()  # Expect only one user for given id

            if not row:
                return None  # No user found

            user_data = {
                "id": row[0],
                "first_name": row[1],
                "last_name": row[2],
                "email": row[3],
                "age": row[4],
                "gender": row[5],
                "state": row[6],
                "street_address": row[7],
                "postal_code": row[8],
                "city": row[9],
                "country": row[10],
                "latitude": row[11],
                "longitude": row[12],
                "traffic_source": row[13],
                "created_at": row[14],
            }

            return user_data

        except Exception as e:
            print(f"Error in search_user: {e}")
            return None


    def search_user_order(self, user_id):
        try:
            conn = get_conn()
            cur = conn.cursor()
            cur.execute("SELECT * FROM orders WHERE user_id = %s", (user_id,))
            row = cur.fetchone()
            data=[
                {
                    "order_id": row[0],
                    "user_id": row[1],
                    "status": row[2],
                    "gender": row[3],
                    "num_of_item": row[4],
                    "created_at": row[5],
                    "returned_at": row[6],
                    "shipped_at": row[7],
                    "delivered_at": row[8],
                }
            ]
            if not row:
                return None
            return data

        except Exception as e:
            print(f"Error in search_user_order: {e}")
            return []
class order_info:
    def get_orders_for_user(self, user_id):
        try:
            conn = get_conn()
            cur = conn.cursor()
            cur.execute("""
                        SELECT order_id,
                               user_id,
                               status,
                               gender,
                               num_of_item,
                               created_at,
                               returned_at,
                               shipped_at,
                               delivered_at
                        FROM orders
                        WHERE user_id = %s
                        ORDER BY created_at DESC
                        """, (user_id,))
            rows = cur.fetchall()

            orders = [
                {
                    "order_id": row[0],
                    "user_id": row[1],
                    "status": row[2],
                    "gender": row[3],
                    "num_of_item": row[4],
                    "created_at": row[5],
                    "returned_at": row[6],
                    "shipped_at": row[7],
                    "delivered_at": row[8],
                }
                for row in rows
            ]
            return orders

        except Exception as e:
            print(f"Error in get_orders_for_user: {e}")
            return []
