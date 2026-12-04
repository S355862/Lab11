from dataclasses import dataclass

@dataclass
class Tratta:
    id : int
    id_stazione1 : int
    id_stazione2 : int
    distanza : int
    tipo : str
    durata : str
    anno : int

    def __str__(self):
         return f"{self.id} {self.id_stazione1} {self.id_stazione2} {self.distanza} {self.tipo} {self.durata} {self.anno}"
