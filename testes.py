from lab import pode_ler, CASOS
for nome,sessao,pedido,esperado in CASOS:
    assert pode_ler(sessao,pedido) is esperado, nome
assert pode_ler({'id':'bia','ativa':True},None) is False
assert pode_ler({'ativa':True},{'dono':None}) is False
print("Testes concluídos sem divergências.")
