import pandas as pd
import os
from datetime import datetime

from filter import Filter
from group import Group


class Main:
    filename = None
    endfilename = None

    def __init__(self, filename):
        self.filename = os.path.join('..', 'data', 'import', filename)

        if __name__ == "__main__":
            self.start()

    def start(self):
        df = self.read_file()

        if df is not None:
            # Toda a lógica vem aqui dentro
            df_filtered = self.filter(df)

            if df_filtered.empty:
                print("O sistema está funcionando perfeitamente!")
                self.close()

            new_df = self.calculate(df_filtered)

            if new_df is None:
                print("Erro ao encontrar as colunas de agrupamento e soma.")

            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            new_filename = f"resultado-{timestamp}{self.endfilename}"

            new_df.to_excel(os.path.join('..', 'data', 'export', new_filename), sheet_name="Dados", index=False) if self.endfilename=='.xlsx' else new_df.to_csv(os.path.join('..', 'data', 'export', new_filename), index=False)
            print("Arquivo exportado com sucesso!")

        self.close()

    def calculate(self, df):
        group = Group(input("Insira o campo de agrupamento: "), input("Insira o campo de soma: "))
        new_df = group.create_groups(df)
        return new_df

    def read_file(self):
        df = None
        try:

            if self.filename.endswith('.xlsx'):
                df = pd.read_excel(self.filename)
                self.endfilename = ".xlsx"

            elif self.filename.endswith('.csv'):
                df = pd.read_csv(self.filename)
                self.endfilename = ".csv"

            else:
                print('Formato não suportado.')
                exit()

            print(f"\nProcessando dados do arquivo: {self.filename}")
            return df

        except FileNotFoundError:
            print(f"Erro: Arquivo {self.filename} não foi encontrado.")
            return None
        except Exception as e:
            print(f"Erro: {e}")
            return None

    def filter(self, df):
        filter = Filter(input("Insira o nome da coluna de status: "),
                        input("Insira o nome dos status separados por vírgula (ex: Aprovado, Reprovado): "))
        df = filter.filter(df)
        if df is not None:
            return df
        else:
            print("Erro ao encontrar a coluna de status.")
            self.close()

    def close(self):
        exit()


Main(input("Insira o nome do arquivo: "))
