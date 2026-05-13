selecoes = {
    "brasil": "bra",
    "argentina": "arg",
    "uruguai": "uru",
    "colombia": "col",
    "equador": "ecu",
    "paraguai": "par",

    "estados unidos": "usa",
    "mexico": "mex",
    "canada": "can",
    "panama": "pan",
    "haiti": "hai",
    "curacao": "cuw",

    "inglaterra": "eng",
    "franca": "fra",
    "espanha": "esp",
    "alemanha": "ger",
    "portugal": "por",
    "holanda": "ned",
    "belgica": "bel",
    "croacia": "cro",
    "suica": "sui",
    "austria": "aut",
    "escocia": "sco",
    "noruega": "nor",
    "suecia": "swe",
    "turquia": "tur",
    "republica tcheca": "cze",
    "bosnia": "bih",

    "marrocos": "mar",
    "senegal": "sen",
    "egito": "egy",
    "gana": "gha",
    "argelia": "alg",
    "costa do marfim": "civ",
    "tunisia": "tun",
    "rd congo": "cod",
    "africa do sul": "rsa",
    "cabo verde": "cpv",

    "japao": "jpn",
    "coreia do sul": "kor",
    "ira": "irn",
    "arabia saudita": "ksa",
    "australia": "aus",
    "qatar": "qat",
    "iraque": "irq",
    "jordania": "jor",
    "uzbequistao": "uzb",

    "nova zelandia": "nzl"
}

votos = {sigla: 0 for sigla in selecoes.values()}
branco = 0

while True:
    print("\n" + "="*30)
    print("BOLÃO DA COPA DO MUNDO")
    print("="*30)

    for nome, sigla in selecoes.items():
        print(f"{nome.title()} ({sigla.upper()})")

    voto = input("\nDigite a sigla ou 'encerrar': ").lower()

    if voto == "encerrar":
        print("Encerrando votação...")
        break
    elif voto in votos:
        votos[voto] += 1
    elif voto == "0":
        branco += 1
    else:
        print("VOTO NULO")

def mostrar_campeao(selecoes, votos):
    maior = max(votos.values())
    
    campeoes = [sigla for sigla, qtd in votos.items() if qtd == maior]

    if maior == 0:
        print("\nNenhum voto foi registrado.")
        return

    print("\n" + "="*30)
    print("CAMPEÃO DO BOLÃO")
    print("="*30)

    if len(campeoes) == 1:
        # encontrar nome pelo sigla
        for nome, sigla in selecoes.items():
            if sigla == campeoes[0]:
                print(f"Campeão: {nome.title()} ({sigla.upper()}) com {maior} votos")
                break
    else:
        print("Empate entre:")
        for sigla in campeoes:
            for nome, s in selecoes.items():
                if s == sigla:
                    print(f"- {nome.title()} ({sigla.upper()}) com {maior} votos")

print("\n" + "#"*30)
print("RESULTADO DO BOLÃO")
print("#"*30)

total = 0

for nome, sigla in selecoes.items():
    qtd = votos[sigla]
    print(f"{nome.title():20}: {qtd}")
    total += qtd

print(f"Abstenção/Branco: {branco}")
print("-"*30)
print(f"Total de votos: {total + branco}")

mostrar_campeao(selecoes, votos)
