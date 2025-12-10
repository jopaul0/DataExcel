import pandas as pd

def filter(filename):
    df = None
    try:
        if filename.endswith('.xlsx'):
            df = pd.read_excel(filename)

        elif filename.endswith('.csv'):
            df = pd.read_csv(filename)

        else:
            print('Formato não suportado.')
            exit()

        print(f"\nProcessando dados do arquivo: {filename}")
        print(df)

    except FileNotFoundError:
        print(f"Erro: Arquivo {filename} não foi encontrado.")
    except Exception as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    filter(input("Insira o nome do arquivo: "))