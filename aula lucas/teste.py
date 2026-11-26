#aqui vou desenvolver um código test para revisão  .
import os
import time

# =====================================================================
# ESTRUTURA DE DADOS EM MEMÓRIA (ARRAY DE DICIONÁRIOS)
# =====================================================================
# Pré-populado com alguns dados para facilitar seus testes imediatos
catalogo_motores = [
    {
        "id": 1,
        "modelo": "W22 IR3 Premium",
        "fabricante": "WEG",
        "potencia_cv": 10.0,
        "tensao_v": "220/380V",
        "rpm": 1760,
        "fases": "Trifásico",
        "status": "Ativo"
    },
    {
        "id": 2,
        "modelo": "M2BAX 90L",
        "fabricante": "ABB",
        "potencia_cv": 3.0,
        "tensao_v": "380/660V",
        "rpm": 3500,
        "fases": "Trifásico",
        "status": "Em Manutenção"
    },
    {
        "id": 3,
        "modelo": "Rural Monofásico",
        "fabricante": "Eberle",
        "potencia_cv": 2.0,
        "tensao_v": "110/220V",
        "rpm": 1730,
        "fases": "Monofásico",
        "status": "Ativo"
    }
]

proximo_id = 4  # Controle de auto-incremento de ID

# =====================================================================
# FUNÇÕES UTILITÁRIAS E DE VALIDAÇÃO
# =====================================================================
def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def pausar():
    input("\nPressione [ENTER] para continuar...")

def ler_float(mensagem):
    while True:
        try:
            valor = float(input(mensagem).replace(',', '.'))
            if valor <= 0:
                print("❌ O valor deve ser maior que zero.")
                continue
            return valor
        except ValueError:
            print("❌ Entrada inválida. Digite um número válido (ex: 7.5).")

def ler_int(mensagem):
    while True:
        try:
            valor = int(input(mensagem))
            if valor <= 0:
                print("❌ O valor deve ser maior que zero.")
                continue
            return valor
        except ValueError:
            print("❌ Entrada inválida. Digite um número inteiro.")

def buscar_indice_por_id(id_motor):
    """Retorna o índice do motor no array ou -1 se não encontrar."""
    for i, motor in enumerate(catalogo_motores):
        if motor["id"] == id_motor:
            return i
    return -1

# =====================================================================
# OPERAÇÕES DO SISTEMA (CRUD + RELATÓRIOS)
# =====================================================================
def cadastrar_motor():
    global proximo_id
    print("\n" + "="*50)
    print("➕ CADASTRAR NOVO MOTOR")
    print("="*50)

    modelo = input("Modelo do motor: ").strip()
    fabricante = input("Fabricante (ex: WEG, Siemens, ABB): ").strip()
    potencia = ler_float("Potência (em CV): ")
    tensao = input("Tensão nominal (ex: 220/380V): ").strip()
    rpm = ler_int("Rotação (RPM): ")
    
    print("Tipo de alimentação: [1] Monofásico | [2] Trifásico")
    op_fase = input("Escolha (padrão 2): ").strip()
    fases = "Monofásico" if op_fase == "1" else "Trifásico"

    print("Status inicial: [1] Ativo | [2] Em Manutenção | [3] Estoque")
    op_status = input("Escolha (padrão 1): ").strip()
    mapa_status = {"1": "Ativo", "2": "Em Manutenção", "3": "Estoque"}
    status = mapa_status.get(op_status, "Ativo")

    novo_motor = {
        "id": proximo_id,
        "modelo": modelo,
        "fabricante": fabricante,
        "potencia_cv": potencia,
        "tensao_v": tensao,
        "rpm": rpm,
        "fases": fases,
        "status": status
    }

    # Função de array: .append()
    catalogo_motores.append(novo_motor)
    proximo_id += 1
    print(f"\n✅ Motor '{modelo}' cadastrado com sucesso! (ID: {novo_motor['id']})")

def listar_motores(lista=None, titulo="CATÁLOGO COMPLETO DE MOTORES"):
    dados = catalogo_motores if lista is None else lista
    print("\n" + "="*95)
    print(f"📋 {titulo} (Total: {len(dados)})")
    print("="*95)

    if not dados:
        print("Nenhum motor encontrado para exibição.")
        return

    # Cabeçalho formatado
    print(f"{'ID':<4} | {'FABRICANTE':<12} | {'MODELO':<18} | {'POTÊNCIA':<10} | {'TENSÃO':<10} | {'RPM':<6} | {'STATUS':<14}")
    print("-" * 95)

    for m in dados:
        pot_str = f"{m['potencia_cv']} CV"
        print(f"{m['id']:<4} | {m['fabricante']:<12} | {m['modelo']:<18} | {pot_str:<10} | {m['tensao_v']:<10} | {m['rpm']:<6} | {m['status']:<14}")
    print("="*95)

def buscar_motores():
    print("\n" + "="*50)
    print("🔍 BUSCAR E FILTRAR MOTORES")
    print("="*50)
    print("[1] Buscar por Fabricante ou Modelo")
    print("[2] Filtrar por Potência Mínima (CV)")
    print("[3] Filtrar por Status")
    opcao = input("Escolha o tipo de busca: ").strip()

    # Uso de List Comprehension e filter() para manipular o array
    if opcao == "1":
        termo = input("Digite o termo de busca: ").strip().lower()
        resultados = [
            m for m in catalogo_motores 
            if termo in m["modelo"].lower() or termo in m["fabricante"].lower()
        ]
        listar_motores(resultados, f"RESULTADOS PARA '{termo.upper()}'")

    elif opcao == "2":
        pot_min = ler_float("Digite a potência mínima (CV): ")
        resultados = list(filter(lambda m: m["potencia_cv"] >= pot_min, catalogo_motores))
        listar_motores(resultados, f"MOTORES COM POTÊNCIA >= {pot_min} CV")

    elif opcao == "3":
        status_busca = input("Digite o status (Ativo / Em Manutenção / Estoque): ").strip().lower()
        resultados = [m for m in catalogo_motores if status_busca in m["status"].lower()]
        listar_motores(resultados, f"MOTORES COM STATUS '{status_busca.upper()}'")
    else:
        print("❌ Opção de busca inválida.")

def atualizar_motor():
    listar_motores()
    if not catalogo_motores:
        return

    id_alvo = ler_int("\nDigite o ID do motor que deseja editar: ")
    indice = buscar_indice_por_id(id_alvo)

    if indice == -1:
        print(f"❌ Motor com ID {id_alvo} não encontrado.")
        return

    motor = catalogo_motores[indice]
    print(f"\n✏️ Editando: {motor['fabricante']} - {motor['modelo']} (Deixe em branco para manter o atual)")

    novo_modelo = input(f"Modelo [{motor['modelo']}]: ").strip()
    novo_fab = input(f"Fabricante [{motor['fabricante']}]: ").strip()
    nova_tensao = input(f"Tensão [{motor['tensao_v']}]: ").strip()
    novo_status = input(f"Status [{motor['status']}]: ").strip()

    if novo_modelo: motor["modelo"] = novo_modelo
    if novo_fab: motor["fabricante"] = novo_fab
    if nova_tensao: motor["tensao_v"] = nova_tensao
    if novo_status: motor["status"] = novo_status

    alterar_pot = input(f"Alterar potência atual ({motor['potencia_cv']} CV)? [s/N]: ").strip().lower()
    if alterar_pot == 's':
        motor["potencia_cv"] = ler_float("Nova potência (CV): ")

    print("\n✅ Dados do motor atualizados com sucesso!")

def remover_motor():
    listar_motores()
    if not catalogo_motores:
        return

    id_alvo = ler_int("\nDigite o ID do motor que deseja EXCLUIR: ")
    indice = buscar_indice_por_id(id_alvo)

    if indice == -1:
        print(f"❌ Motor com ID {id_alvo} não encontrado.")
        return

    motor = catalogo_motores[indice]
    confirmacao = input(f"⚠️ Tem certeza que deseja remover '{motor['fabricante']} {motor['modelo']}'? [s/N]: ").strip().lower()

    if confirmacao == 's':
        # Função de array: .pop()
        removido = catalogo_motores.pop(indice)
        print(f"🗑️ Motor '{removido['modelo']}' removido da memória.")
    else:
        print("Operação cancelada.")

def ordenar_e_estatisticas():
    if not catalogo_motores:
        print("\n⚠️ Catálogo vazio. Cadastre motores primeiro.")
        return

    print("\n" + "="*50)
    print("📊 ESTATÍSTICAS E ORDENAÇÃO DO PARQUE DE MOTORES")
    print("="*50)

    # Funções agregadoras sobre o array
    total_motores = len(catalogo_motores)
    soma_potencia = sum(m["potencia_cv"] for m in catalogo_motores)
    maior_motor = max(catalogo_motores, key=lambda m: m["potencia_cv"])
    menor_motor = min(catalogo_motores, key=lambda m: m["potencia_cv"])

    print(f"• Total de motores cadastrados : {total_motores}")
    print(f"• Potência instalada total     : {soma_potencia:.2f} CV ({soma_potencia * 0.7355:.2f} kW)")
    print(f"• Maior potência               : {maior_motor['modelo']} ({maior_motor['potencia_cv']} CV)")
    print(f"• Menor potência               : {menor_motor['modelo']} ({menor_motor['potencia_cv']} CV)")

    # Ordenação com sorted() sem alterar a ordem original de cadastro
    ordenados_potencia = sorted(catalogo_motores, key=lambda m: m["potencia_cv"], reverse=True)
    listar_motores(ordenados_potencia, "RANKING POR POTÊNCIA (MAIOR PARA MENOR)")

# =====================================================================
# LOOP PRINCIPAL (MENU INTERATIVO)
# =====================================================================
def iniciar_sistema():
    while True:
        limpar_tela()
        print("==================================================")
        print("⚙️  SISTEMA DE GESTÃO E CADASTRO DE MOTORES v1.0")
        print("==================================================")
        print("1. ➕ Cadastrar novo motor")
        print("2. 📋 Listar todos os motores")
        print("3. 🔍 Buscar / Filtrar motores")
        print("4. ✏️  Atualizar dados de um motor")
        print("5. 🗑️  Remover motor")
        print("6. 📊 Estatísticas e Ranking de Potência")
        print("0. 🚪 Sair")
        print("==================================================")
        
        opcao = input("Selecione uma opção: ").strip()

        if opcao == "1":
            cadastrar_motor()
            pausar()
        elif opcao == "2":
            listar_motores()
            pausar()
        elif opcao == "3":
            buscar_motores()
            pausar()
        elif opcao == "4":
            atualizar_motor()
            pausar()
        elif opcao == "5":
            remover_motor()
            pausar()
        elif opcao == "6":
            ordenar_e_estatisticas()
            pausar()
        elif opcao == "0":
            print("\nEncerrando sistema... Até logo!")
            time.sleep(1)
            break
        else:
            print("\n❌ Opção inválida! Tente novamente.")
            time.sleep(1)

if __name__ == "__main__":
    iniciar_sistema()