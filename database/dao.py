from database.DB_connect import DBConnect
from model.stazione import Station
from model.tratta import Tratta


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def read_all_stations(anno):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT DISTINCT s.id, s.nome, s.localita, s.altitudine, s.binari, s.attiva 
                         FROM tratta t , stazione s 
                         WHERE (t.id_stazione1 = s.id OR t.id_stazione2 = s.id) AND t.anno <= %s"""
        cursor.execute(query,(anno, ))
        result = []
        for row in cursor:
            s = Station(**row)
            result.append(s)
        return result

    @staticmethod
    def read_all_tratte(anno):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT *
                         FROM tratta 
                         WHERE anno <= %s """
        cursor.execute(query,(anno, ))
        result = []
        for row in cursor:
            t = Tratta(**row)
            result.append(t)
        return result
