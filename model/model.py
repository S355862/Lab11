import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._lista_stazioni = []
        self._dizionario_tratte = {}
        self._dizionario_stazioni = {}

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self._dizionario_stazioni.clear()
        self._lista_stazioni = DAO.read_all_stations(year)
        for stazione in self._lista_stazioni:
            self._dizionario_stazioni[stazione.id]  =stazione

        self.G = nx.Graph()
        #aggiungiamo i nodi
        self.G.add_nodes_from(self._lista_stazioni)

        #passiamo ad agggiungere gli archi
        tratte = DAO.read_all_tratte(year)

        for tratta in tratte:
            #id_tratta = row.id
            id1 = tratta.id_stazione1
            id2 = tratta.id_stazione2
            s1 = self._dizionario_stazioni[id1]
            s2 = self._dizionario_stazioni[id2]
            if self.G.has_edge(s1,s2):
                self.G[s1][s2]['peso'] += 1
            else:
                self.G.add_edge(s1,s2, peso = 1)
        self._dizionario_tratte.clear()
        return self.G

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return self._lista_stazioni

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return nx.degree(self.G, node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        # TODO
        albero = nx.dfs_tree(self.G, start)
        #faccio il ciclo per non considerare il nodo di partenza
        nodi = [a for a in albero.nodes() if a != start]
        return nodi