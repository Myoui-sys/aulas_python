# ID 1
idade = 21

if idade >= 21:
    print("Permitido")

# ID 2

formaDePagamento = "Cartão de crédito"
validade = True

if formaDePagamento == "Cartão de crédito" and validade:
    print("Pagamento liberado")


# ID 3
cnh = True
validade = True
categorias = ["A", "B", "C", "D", "E", "AB", "AC", "AD", "AE"]

minha_categoria = "B"

if cnh and validade and (minha_categoria in categorias):
    print("A CNH está válida e pertence a uma categoria aceita!")

# ID 4

idadeNegada = 20

if idadeNegada < 21:
    print ("Negado")

# ID 5

cnh_numero = "1234678901"  

if len(cnh_numero) < 11:
    print("Resultado ID #5: Negar cadastro (Menos de 11 dígitos)")

