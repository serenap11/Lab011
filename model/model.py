from collections import deque
import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._stazioni = {}

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G = nx.Graph()
        self._stazioni = DAO.get_stazioni()
        if not self._stazioni:
            print("Errore nel get_stazioni")

        tratte = DAO.get_tratte(year)
        if not tratte:
            print("Errore nel get_tratte")
            return

        for id_1, id_2 in tratte:
            s1 = self._stazioni.get(id_1)
            s2 = self._stazioni.get(id_2)
            if s1 is not None and s2 is not None:
                self.G.add_node(s1)
                self.G.add_node(s2)
                self.G.add_edge(s1, s2)



    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        if node not in self.G:
            return 0
        else:
            return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachble_bfs_treet(self, start):
        if start not in self.G:
            return []
        tree = nx.bfs_tree(self.G, start)
        return [node for node in tree.nodes if node!=start]

    def get_reachable_iterative(self, start):
        if start not in self.G:
            return []

        visitati = {start}
        da_visitare = deque([start])
        raggiungibili = []

        while da_visitare:
            corrente = da_visitare.popleft()
            for vicino in self.G.neighbors(corrente):
                if vicino not in visitati:
                    visitati.add(vicino)
                    da_visitare.append(vicino)
                    raggiungibili.append(vicino)
        return raggiungibili

    def get_reachable_recursive(self, start):
        if start not in self.G:
            return []

        visitati = set()
        raggiungibili = []

        def _dfs(curr):
            visitati.add(curr)
            for vicino in self.G.neighbors(curr):
                if vicino not in visitati:
                    raggiungibili.append(vicino)
                    _dfs(vicino)

        _dfs(start)

        return raggiungibili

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
        bfs = self.get_reachble_bfs_treet(start)
        iter = self.get_reachable_iterative(start)
        rec = self.get_reachable_recursive(start)

        return bfs