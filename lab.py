"""Política local de leitura de pedidos fictícios. Não acessa nenhuma aplicação."""
from painel import mostrar

def pode_ler(sessao, pedido):
    if not sessao or not pedido:
        return False
    usuario = sessao.get('id')
    return (isinstance(usuario,str) and bool(usuario.strip())
            and sessao.get('ativa') is True and usuario == pedido.get('dono'))

# Situação, sessão já validada pelo servidor, registro da loja, decisão esperada.
CASOS = [
    ('Pedido próprio', {'id':'bia','ativa':True}, {'dono':'bia'}, True),
    ('Outro cliente', {'id':'rui','ativa':True}, {'dono':'bia'}, False),
    ('Sem sessão', None, {'dono':'bia'}, False),
    ('Sessão expirada', {'id':'bia','ativa':False}, {'dono':'bia'}, False),
    ('Dono ausente', {'id':'bia','ativa':True}, {'numero':7}, False),
    ('Identidade vazia', {'id':'','ativa':True}, {'dono':''}, False),
]

def rotulo(valor):
    return 'Permitir' if valor else 'Negar'

if __name__=='__main__':
    linhas = []
    for nome,sessao,pedido,esperado in CASOS:
        obtido = pode_ler(sessao,pedido)
        linhas.append([nome,rotulo(esperado),rotulo(obtido),'OK' if obtido == esperado else 'Rever'])
    ok = sum(r[-1]=='OK' for r in linhas)
    mostrar(6, 'Quem pode ver este pedido?', 'APPSEC  /  AUTORIZAÇÃO',
            [('Casos',len(CASOS)),('Conformes',ok),('Divergências',len(CASOS)-ok)],
            ['Situação','Esperado','Obtido','Teste'],linhas,
            'Por que existe um caso que permite a leitura?',
            'Uma regra que nega tudo também impede o cliente certo de ver a compra. O teste positivo protege essa funcionalidade.')
    if ok != len(CASOS):
        raise SystemExit(1)
