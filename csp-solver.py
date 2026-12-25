class guest():
    def __init__(self,name,family,confilict=None,elderly=False):
        self.name = name
        self.family = family
        self.confilict = confilict
        self.elderly = elderly

        self.table = None