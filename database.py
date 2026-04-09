import pyodbc
from config import Config

class Database:
    @staticmethod
    def get_connection():
        return pyodbc.connect(Config.get_connection_string())
    
    @staticmethod
    def execute_query(query, params=None, fetch=False):
        conn = Database.get_connection()
        cursor = conn.cursor()
        try:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            if fetch:
                result = cursor.fetchall()
                conn.close()
                return result
            else:
                conn.commit()
                conn.close()
                return cursor.rowcount
        except Exception as e:
            conn.close()
            raise e
