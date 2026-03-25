import pandas as pd
import numpy as np # O numpy ajuda a criar condições rápidas no Pandas

print("****** NOTAS ACADÊMICAS 2º PERÍODO ******")
nome = input("Digite seu nome: ")

# 1. Criando dados
dados_academicos = {
    'Materia': ['Lógica de Programação', 'Redes de Computadores', 'Sistemas Operacionais'],
    'Nota_AV1': [9.5, 5.0, 9.0],
    'Nota_AV2': [9.0, 4.5, 10.0]
}

# 2. Criando o DataFrame
df = pd.DataFrame(dados_academicos)
 
# 3. Criando a coluna de Média Final
# Somamos as duas colunas e dividimos por 2
df['Media_Final'] = (df['Nota_AV1'] + df['Nota_AV2']) / 2

# 4. Criando a coluna de Status
# Se a Media_Final for >= 7, coloca 'Aprovado', senão coloca 'Recuperação'
df['Status'] = np.where(df['Media_Final'] >= 7.0, 'Aprovado', 'Recuperação')

print(f"\nProcessando notas de: {nome}")
print("-" * 40)
print(df)
print("-" * 40)

if df['Media_Final'].mean() >= 7.0:
    print(f"Parabéns, {nome}! Sua média geral está ótima.")
else:
    print(f"Atenção, {nome}, foco nas matérias em recuperação!")