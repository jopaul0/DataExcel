class Group:
    col = "Equipamento"
    sum_col = "Tempo_Gasto_Minutos"

    def __init__(self, col, sum_col):
        self.col = col
        self.sum_col = sum_col

    def create_groups(self, df):
        new_df = None
        try:
            new_df = df.groupby(self.col).agg(
                tempo_total=(self.sum_col, "sum"),
                ocorrencias_totais=(self.sum_col, "count")
            ).reset_index()
            print(new_df)
            return new_df
        except Exception as e:
            print(e)
            return None
