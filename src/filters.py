class Filter:
    name_col = 'status'
    status_col = ['APROVADO', 'REPROVADO']

    def __init__(self, name_col, status_col):
        self.name_col = name_col
        self.status_col = status_col.split(',')
        self.status_col = [line.strip() for line in self.status_col]

    def filter(self, df):
        try:
            df = df[df[self.name_col].isin(self.status_col)]
            return df
        except Exception as e:
            print(e)
            return None