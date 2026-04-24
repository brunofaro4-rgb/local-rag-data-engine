import json
import os
import re
from docx import Document


def filtrar_valor(valor):
    if valor is None or str(valor).strip() in ["", "[]", "{}", "None", "null", "Não tem"]:
        return "Não tem"
    return str(valor).strip()


def limpar_nome_cientifico(nome_sujo):
    nome_limpo = nome_sujo.replace(":", " ").replace(",", " ").replace("-", " ")
    palavras = nome_limpo.split()
    if len(palavras) >= 2:
        return f"{palavras[0]} {palavras[1]}".title()
    elif len(palavras) == 1:
        return palavras[0].title()
    return "Desconhecido"


def gerar_word_agregado():
    print("\n" + "=" * 60)
    print("--- RELATÓRIO: APENAS PORTUGAL E ICUP >= 3 ---")
    print("=" * 60)

    pasta_res = "./resultados"
    if not os.path.exists(pasta_res):
        print("[!] ERRO: A pasta 'resultados' não existe.")
        return

    ficheiros_json = [f for f in os.listdir(pasta_res) if f.endswith(".json")]
    animais_agregados = {}
    animais_rejeitados = 0

    for f_json in ficheiros_json:
        with open(os.path.join(pasta_res, f_json), "r", encoding="utf-8") as f:
            try:
                conteudo = f.read().replace("```json", "").replace("```", "").strip()
                dados = json.loads(conteudo)
                if not isinstance(dados, list): dados = [dados]

                for animal in dados:
                    nome_cru = animal.get("Nome Científico", animal.get("Nome Cientifico", ""))
                    nome_base = filtrar_valor(nome_cru)

                    if nome_base == "Não tem": continue
                    nome_oficial = limpar_nome_cientifico(nome_base)

                    # ---------------------------------------------------------
                    # FILTRAGEM AGRESSIVA (O SEGURANÇA DA DISCOTECA)
                    # ---------------------------------------------------------

                    # 1. Filtro de Portugal
                    pt_status = str(animal.get("Presença em Portugal (Sim/Não)", "")).strip().lower()
                    if "sim" not in pt_status:
                        animais_rejeitados += 1
                        continue  # Vai à vida dele

                    # 2. Filtro ICUP
                    icup_str = str(animal.get("Índice ICUP (0-5)", "0"))
                    # Extrair apenas o dígito, caso a IA escreva "Nível 3" em vez de "3"
                    numeros = re.findall(r'\d', icup_str)
                    icup_val = int(numeros[0]) if numeros else 0

                    if icup_val < 3:
                        animais_rejeitados += 1
                        continue  # Não é perigoso o suficiente, salta fora

                    # ---------------------------------------------------------

                    chave = nome_oficial.lower()

                    # Gravar e cruzar dados dos que passaram nos testes
                    if chave not in animais_agregados:
                        animais_agregados[chave] = {"Nome Científico": nome_oficial}
                        for k, v in animal.items():
                            if k.lower() not in ["nome científico", "nome cientifico"]:
                                animais_agregados[chave][k] = filtrar_valor(v)
                    else:
                        for k, v in animal.items():
                            if k.lower() in ["nome científico", "nome cientifico"]: continue

                            if k not in animais_agregados[chave]:
                                animais_agregados[chave][k] = filtrar_valor(v)
                            else:
                                valor_antigo = animais_agregados[chave][k]
                                valor_novo = filtrar_valor(v)

                                if valor_antigo == "Não tem" and valor_novo != "Não tem":
                                    animais_agregados[chave][k] = valor_novo
                                elif valor_antigo != "Não tem" and valor_novo != "Não tem" and valor_novo.lower() not in valor_antigo.lower():
                                    animais_agregados[chave][k] = f"{valor_antigo} | {valor_novo}"
            except Exception as e:
                print(f"[!] Ficheiro {f_json} corrompido pela IA. Ignorado.")
                continue

    doc = Document()
    doc.add_heading('Relatório: Fauna de Alto Risco em Portugal (ICUP >= 3)', 0)

    for chave, dados_animal in animais_agregados.items():
        doc.add_heading(dados_animal["Nome Científico"], level=1)
        for k, v in dados_animal.items():
            if k != "Nome Científico":
                p = doc.add_paragraph()
                p.add_run(f"{k}: ").bold = True
                p.add_run(v)

    doc.save("Relatorio_Filtrado_Afonso.docx")
    print(f"[*] Animais barrados à porta (Fora de PT ou ICUP baixo): {animais_rejeitados}")
    print(f"[+] SUCESSO! Relatório filtrado gerado.")
    print("=" * 60)


if __name__ == "__main__":
    gerar_word_agregado()