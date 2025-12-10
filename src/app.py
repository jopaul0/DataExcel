import pandas as pd
from filters import Filter

class Main:
    filename = None

    def __init__(self, filename):
        self.filename = filename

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




        self.close()

    def read_file(self):
        df = None
        try:
            if self.filename.endswith('.xlsx'):
                df = pd.read_excel(self.filename)

            elif self.filename.endswith('.csv'):
                df = pd.read_csv(self.filename)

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
        filter = Filter(input("Insira o nome da coluna de status: "), input("Insira o nome dos status separados por vírgula (ex: Aprovado, Reprovado): "))
        df = filter.filter(df)
        if df is not None:
            print(df)
            return df
        else:
            print("Erro ao encontrar a coluna de status.")
            self.close()

    def close(self):
        exit()



Main(input("Insira o nome do arquivo: "))
