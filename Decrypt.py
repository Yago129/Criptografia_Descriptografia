
# OBJETIVO DO PROJETO:
# Este programa lê uma mensagem inserida pelo usuário, converte para ASCII
# e aplica uma criptografia matemática baseada em módulo.
#
# Funções deste arquivo:
# 1. Ler mensagem digitada pelo usuário.
# 2. Converter caracteres para ASCII.
# 3. Aplicar criptografia: (a * ascii + b) % 256.
# 4. Montar uma árvore binária completa com os valores criptografados.
# 5. Percorrer a árvore em pós-ordem.
# 6. Gerar arquivo Msg.json.
# 7. Gerar imagem tree.png com Matplotlib.
#
# O valor 'a' é sempre ímpar para garantir inverso multiplicativo.

import json, sys

def egcd(a,b):
    if b==0:
        return (a,1,0)
    g,x1,y1 = egcd(b, a%b)
    return (g, y1, x1 - (a//b)*y1)

def modinv(a, m):
    g,x,y = egcd(a,m)
    if g != 1:
        raise Exception("Multiplicative inverse does not exist for a=%d mod %d" % (a,m))
    return x % m

def decrypt_values(enc, a, b):
    inv_a = modinv(a, 256)
    vals = [ (inv_a * ((v - b) % 256)) % 256 for v in enc ]
    chars = ''.join(chr(v) for v in vals)
    return chars

def main():
    try:
        with open('Msg.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        print('Arquivo Msg.json não encontrado no diretório atual.')
        sys.exit(1)
    enc = data.get('encrypted_values', [])
    a = data.get('a')
    b = data.get('b')
    if a is None or b is None:
        print('Chaves não encontradas no arquivo Msg.json')
        sys.exit(1)
    try:
        msg = decrypt_values(enc, a, b)
    except Exception as e:
        print('Erro ao descriptografar:', e)
        sys.exit(1)
    print('Mensagem descriptografada:')
    print(msg)

if __name__ == "__main__":
    main()
