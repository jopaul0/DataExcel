class Filter:
    col = 'status'
    lines = ['APROVADO', 'REPROVADO']

    def __init__(self, col, lines):
        self.col = col
        self.lines = lines.split(',')
        self.lines = [line.strip() for line in self.lines]

    def filter(self, df):
        try:
            df = df[df[self.col].isin(self.lines)]
            return df
        except Exception as e:
            print(e)
            return None