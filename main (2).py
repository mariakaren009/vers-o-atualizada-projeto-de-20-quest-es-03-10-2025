#exemplo1:
clientes=[]
clientes.append({'nome': 'João', 'email': 'joao@email.com', 'telefone': '123456789'})
clientes.append({'nome': 'Maria', 'email': 'maria@email.com', 'telefone':'987654321'})
clientes.append({'nome': 'cassie', 'email':  'cassie3@email.com', 'telefone': '789456123'})

i=0
while i<len(clientes):
    print(clientes[i])
    
    i+=1

#exemplo2:
estoque=[('produto1', 10), ('produto2', 5)]
estoque.append(('produto3', 7))
estoque.append(('produto4', 10))

i=0 
while i<len(estoque):
    produto, quantidade=estoque[i]
    
    print(f'{produto}: {quantidade}')
    
    i+=1 
    
#exmeplo3:
agenda=[('João', '123456789', 'joao@email.com')]

agenda.append(('Maria', '987654321', 'maria@email.com'))

i=0 

while i<len(agenda):
    nome, telefone, email=agenda[i]
    
    print(f'{nome}-{telefone}-{email}')
    
    i+=1
    
#exemplo4:
notas =[8, 7, 6, 9, 5]
total = 0
i = 0
while i < len(notas):
 total += notas[i]
 i += 1
media = total / len(notas)
if media >= 7:
 print('Aprovado')
else:
 print('Reprovado')

#exemplo5:
despesas = {'aluguel', 'alimentacao', 'transporte'}
despesas.add('saude')
despesas.add('energia')

i = 0
despesas_lista = list(despesas)
while i < len(despesas_lista):
 print(despesas_lista[i])
 i += 1
 
#exemplo6:
palavras = ['python', 'programacao', 'desenvolvimento']
i = 0
while i < len(palavras):
 if palavras[i] == 'python':
  print('Palavra encontrada')
  break
  i += 1
else:
 print('Palavra não encontrada')

#exemplo7:
conjunto1 = {1, 2, 3}
conjunto2 = {3, 4, 5}
conjunto_unido = conjunto1.union(conjunto2)
soma = 0
i = 0
conjunto_lista = list(conjunto_unido)
while i < len(conjunto_lista):
 soma += conjunto_lista[i]
 i += 1
print(soma)

#exemplo8:
compras = [('produto1', 2, 10), ('produto2', 1, 50)]
total = 0
i = 0
while i < len(compras):
 produto, quantidade, preco = compras[i]
 total += quantidade * preco
 i += 1
print(f'Total da compra: {total}')

#exemplo9:
alunos_curso = {'Ana', 'Maria', 'João'}
alunos_palestra = {'Maria', 'José', 'Pedro'}
uniao = alunos_curso.union(alunos_palestra)
interseccao = alunos_curso.intersection(alunos_palestra)
diferenca = alunos_curso.difference(alunos_palestra)
i = 0
uniao_lista = list(uniao)
while i < len(uniao_lista):
 print(f'União: {uniao_lista[i]}')
 i += 1
i = 0
interseccao_lista = list(interseccao)
while i < len(interseccao_lista):
 print(f'Interseção: {interseccao_lista[i]}')
 i += 1
i = 0
diferenca_lista = list(diferenca)
while i < len(diferenca_lista):
 print(f'Diferença: {diferenca_lista[i]}')
 i += 1

#exemplo10:
vendas = [('João', 'Produto A', 100), ('Maria', 'Produto B', 200)]
total_por_vendedor = {}
i = 0
while i < len(vendas):
 vendedor, produto, valor = vendas[i]
 if vendedor not in total_por_vendedor:
  total_por_vendedor[vendedor] = 0
 total_por_vendedor[vendedor] += valor
 i += 1
for vendedor, total in total_por_vendedor.items():
 print(f'{vendedor} vendeu {total}')
    
