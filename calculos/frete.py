def calcular_frete(
    cep_origem,
    cep_destino,
    peso,
    altura,
    largura,
    comprimento
):

    peso_cubico = (altura * largura * comprimento) / 6000

    if peso_cubico > peso:
        peso_final = peso_cubico
    else:
        peso_final = peso

    valor_frete = peso_final * 12

    if cep_origem[:1] != cep_destino[:1]:
        valor_frete += 15

    return {
        'peso_cubico': round(peso_cubico, 2),
        'peso_final': round(peso_final, 2),
        'valor_frete': round(valor_frete, 2)
    }