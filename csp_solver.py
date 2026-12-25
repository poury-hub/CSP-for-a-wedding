class guest():
    def __init__(self,name,family = None,confilict=None,elderly=False):
        self.name = name
        self.family = family or []
        self.confilict = confilict
        self.elderly = elderly

        self.table = None