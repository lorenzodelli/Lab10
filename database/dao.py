from database.DB_connect import DBConnect
from model.filiale import Filiale

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_all_filiali():
        conn = DBConnect.get_connection()
        result = []
        if conn is None:
            print("Errore, connessione al database fallita")
            return result
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM filiale"
        cursor.execute(query)

        for riga in cursor:
            result.append(Filiale(**riga))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_collegamenti(threshold):
        conn = DBConnect.get_connection()
        result = []
        if conn is None:
            print("Errore, connessione al database fallita")
            return result
        cursor = conn.cursor(dictionary=True)
        query = """SELECT LEAST(id_filiale_origine, id_filiale_destinazione) AS f1,
        GREATEST(id_filiale_origine, id_filiale_destinazione) AS f2,
        AVG(importo) AS media
        FROM bonifico
        WHERE id_filiale_origine != id_filiale_destinazione
        GROUP BY f1, f2
        HAVING media >= %s"""
        cursor.execute(query, (threshold,))
        for riga in cursor:
            result.append((riga["f1"], riga["f2"], riga["media"]))
        cursor.close()
        conn.close()
        return result



