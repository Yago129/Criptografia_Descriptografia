# ARQUIVO: Decrypt.py
# Função: Ler Msg.json e recuperar a mensagem original.
#
# Processo:
# - Ler JSON
# - Obter valores criptografados
# - Calcular inverso multiplicativo de 'a'
# - Desfazer criptografia usando:
#      ascii = inv(a) * (cripto - b) % 256
# - Converter para caracteres


import json, math, sys, os, random


def encrypt_message(msg, a, b): 
    vals = [ord(c) for c in msg]
    enc = [ (v * a + b) % 256 for v in vals ]
    return enc

def build_complete_binary_tree(values):
    
    return values[:] 

def post_order(indices, arr, idx=0, result=None):
    if result is None:
        result = []
    n = len(arr)
    if idx >= n:
        return result
    left = 2*idx + 1
    right = 2*idx + 2
    if left < n:
        post_order(indices, arr, left, result)
    if right < n:
        post_order(indices, arr, right, result)
    result.append(arr[idx])
    return result

def node_positions(n):
   
    positions = {}
    def helper(idx, depth, left, right):
        if idx >= n:
            return
        x = (left + right) / 2
        y = -depth
        positions[idx] = (x, y)
        mid = (left + right) / 2
        helper(2*idx+1, depth+1, left, mid)
        helper(2*idx+2, depth+1, mid, right)
    helper(0, 0, 0.0, 1.0)
    return positions

def plot_tree(values, filename='tree.png'):
    n = len(values)
    if n == 0:
        return
    import matplotlib.pyplot as plt
    pos = node_positions(n)
    fig, ax = plt.subplots(figsize=(max(6, n/2), 4))
    for i,(x,y) in pos.items():
        left = 2*i+1
        right = 2*i+2
        if left < n:
            x2,y2 = pos[left]
            ax.plot([x,x2],[y,y2])
        if right < n:
            x2,y2 = pos[right]
            ax.plot([x,x2],[y,y2])
    for i,(x,y) in pos.items():
        ax.scatter([x],[y])
        ax.text(x, y, str(values[i]), ha='center', va='center')
    ax.axis('off')
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()

def main():
 
    msg = input('Digite a mensagem a ser criptografada: ')
    
    random.seed()
    a = random.choice([i for i in range(3,256,2)])
    b = random.randint(0,255)
    enc = encrypt_message(msg, a, b)
    tree = build_complete_binary_tree(enc)
    post = post_order(list(range(len(tree))), tree, 0, [])
    # save JSON
    out = {
        "encrypted_values": enc,
        "a": a,
        "b": b,
        "original_length": len(msg)
    }
    with open('Msg.json','w',encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    # create tree image
    plot_tree(tree, filename='tree.png')
    print('\nCriptografia concluída. Arquivos gerados: Msg.json e tree.png')
    print('Parâmetros (para depuração): a=', a, 'b=', b)
    print('Valores encriptados (ordem original):', enc)
    print('Post-order traversal (lista):', post)
    print('OBS: Em um cenário real de segurança, não é recomendável guardar chaves no mesmo arquivo.')

if __name__ == "__main__":
    main()
