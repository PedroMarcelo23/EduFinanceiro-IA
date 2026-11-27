
def responder(pergunta):
    pergunta = pergunta.lower()

    if "economizar" in pergunta:
        return "Para economizar, anote seus gastos e evite compras desnecessárias."

    elif "dinheiro" in pergunta or "organizar" in pergunta:
        return "Organize seu dinheiro anotando tudo que recebe e tudo que gasta."

    elif "dívida" in pergunta or "divida" in pergunta:
        return "Liste suas dívidas, confira os juros e procure negociar os pagamentos."

    elif "orçamento" in pergunta or "orcamento" in pergunta:
        return "Crie um orçamento mensal separando suas receitas e despesas."

    elif "investir" in pergunta:
        return "Antes de investir, estude as opções e conheça os riscos."

    else:
        return "Não tenho informações suficientes para responder. Tente outra pergunta sobre educação financeira."


print("================================")
print("       EDUFINANCEIRO IA")
print("================================")
print("Olá! Sou seu assistente financeiro.")
print("Digite sair para encerrar.")

while True:
    pergunta = input("\nVocê: ")

    if pergunta.lower() == "sair":
        print("Até mais! Obrigado por utilizar o EduFinanceiro IA!")
        break

    print("EduFinanceiro IA:", responder(pergunta))
