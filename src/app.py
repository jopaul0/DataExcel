import pandas as pd


class Main:
    filename = None

    def __init__(self, filename):
        self.filename = filename

        if __name__ == "__main__":
            self.start()

    def start(self):
        self.read_file()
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
            print(df)
            return df

        except FileNotFoundError:
            print(f"Erro: Arquivo {self.filename} não foi encontrado.")
            return None
        except Exception as e:
            print(f"Erro: {e}")
            return None

    def close(self):
        exit()


if __name__ == "__main__":
    Main(input("Insira o nome do arquivo: "))
