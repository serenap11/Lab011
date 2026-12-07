from database.DB_connect import DBConnect
from model.stazione import Stazione


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_stazioni():
        cnx = DBConnect.get_connection()
        if cnx is None:
            print("Errore di connessione")
            return None

        stazioni = {}
        cursor = cnx.cursor(dictionary=True)
        query = "SELECT * FROM stazione"
        try:
            cursor.execute(query)
            for row in cursor:
                s = Stazione(**row)
                stazioni[s.id] = s
            return stazioni
        except Exception as e:
            print(f"Errore in get_stazioni {e}")
            return None
        finally:
            cursor.close()
            cnx.close()

    @staticmethod
    def get_tratte(anno):
        cnx = DBConnect.get_connection()
        if cnx is None:
            print("Errore di connessione")
            return None

        tratte = []
        cursor = cnx.cursor(dictionary=True)
        query = """
                   SELECT id_stazione1, id_stazione2
                   FROM tratta
                   WHERE anno <= %s
                """
        try:
            cursor.execute(query, (anno,))
            for row in cursor:
                tratte.append((int(row["id_stazione1"]), int(row["id_stazione2"])))
            return tratte
        except Exception as e:
            print(f"Errore in get_tratte {e}")
            return None
        finally:
            cursor.close()
            cnx.close()

