import csv

class OrcamentoImobiliaria:
    def __init__(self, tipo_imovel, quartos, vagas_garagem, tem_criancas, parcelas_contrato):
        self.tipo_imovel = tipo_imovel.strip().lower()
        self.quartos = int(quartos)
        self.vagas_garagem = int(vagas_garagem)
        self.tem_criancas = tem_criancas
        # Garante que as parcelas fiquem estritamente entre 1 e 5
        self.parcelas_contrato = min(max(int(parcelas_contrato), 1), 5)
        self.valor_base_aluguel = 0.0
        self.valor_adicionais = 0.0
        self.valor_contrato_total = 2000.00

    def calcular_aluguel_mensal(self):
        self.valor_adicionais = 0.0  # Reseta adicionais para evitar acúmulo em múltiplos cálculos
        
        # 1. Definição do valor base e adicionais por tipo de imóvel
        if self.tipo_imovel == "apartamento":
            self.valor_base_aluguel = 700.00
            if self.quartos == 2:
                self.valor_adicionais += 200.00
            if self.vagas_garagem > 0:
                self.valor_adicionais += 300.00 * self.vagas_garagem

        elif self.tipo_imovel == "casa":
            self.valor_base_aluguel = 900.00
            if self.quartos == 2:
                self.valor_adicionais += 250.00
            if self.vagas_garagem > 0:
                self.valor_adicionais += 300.00 * self.vagas_garagem

        elif self.tipo_imovel == "estudio" or self.tipo_imovel == "estúdio":
            self.valor_base_aluguel = 1200.00
            if self.vagas_garagem >= 2:
                self.valor_adicionais += 250.00  # Combo das 2 primeiras vagas
                vagas_extras = self.vagas_garagem - 2
                self.valor_adicionais += vagas_extras * 60.00
            elif self.vagas_garagem == 1:
                # Caso escolha apenas 1 vaga no estúdio, assume-se o valor proporcional do combo (250 / 2)
                self.valor_adicionais += 125.00

        total_aluguel = self.valor_base_aluguel + self.valor_adicionais

        # 2. Regra de desconto: Apartamento E não possui crianças (5% de desconto)
        if self.tipo_imovel == "apartamento" and not self.tem_criancas:
            total_aluguel *= 0.95

        return total_aluguel

    def gerar_csv_orcamento(self, nome_arquivo="orcamento_locacao.csv"):
        aluguel_mensal = self.calcular_aluguel_mensal()
        valor_parcela_contrato = self.valor_contrato_total / self.parcelas_contrato

        try:
            with open(nome_arquivo, mode='w', newline='', encoding='utf-8') as arquivo:
                escritor = csv.writer(arquivo)
                # Cabeçalho formatado
                escritor.writerow(["Mes", "Valor Aluguel (R$)", "Parcela Contrato (R$)", "Total Mensal (R$)"])
                
                # Gera a simulação para os 12 meses do ano
                for mes in range(1, 13):
                    # O contrato só soma se o mês atual for menor ou igual ao número de parcelas escolhido
                    parcela_atual = valor_parcela_contrato if mes <= self.parcelas_contrato else 0.0
                    total_mes = aluguel_mensal + parcela_atual
                    
                    escritor.writerow([
                        f"Mês {mes}", 
                        f"{aluguel_mensal:.2f}", 
                        f"{parcela_atual:.2f}", 
                        f"{total_mes:.2f}"
                    ])
            print(f"\n[Sucesso] Arquivo '{nome_arquivo}' gerado com as 12 parcelas!")
        except Exception as e:
            print(f"Erro ao gerar o arquivo CSV: {e}")

# --- Interface de Execução via Terminal ---
if __name__ == "__main__":
    print("=" * 50)
    print("      SISTEMA DE ORÇAMENTOS IMOBILIÁRIA R.M      ")
    print("=" * 50)
    
    # Coleta de dados com tratamento simples de input
    tipo = input("Tipo de imóvel (Apartamento / Casa / Estudio): ")
    quartos = input("Quantidade de quartos (1 ou 2): ")
    vagas = input("Quantidade de vagas de garagem: ")
    criancas_input = input("Possui crianças residindo? (S/N): ").strip().upper()
    tem_criancas = True if criancas_input == "S" else False
    parcelas = input("Parcelamento do contrato de R$ 2.000,00 (1 a 5 vezes): ")

    # Instanciando o objeto da classe
    orcamento = OrcamentoImobiliaria(
        tipo_imovel=tipo, 
        quartos=quartos, 
        vagas_garagem=vagas, 
        tem_criancas=tem_criancas, 
        parcelas_contrato=parcelas
    )

    # Exibição dos resultados na tela
    aluguel_final = orcamento.calcular_aluguel_mensal()
    valor_parc_contrato = orcamento.valor_contrato_total / orcamento.parcelas_contrato
    
    print("\n" + "-" * 40)
    print("          RESUMO DO ORÇAMENTO          ")
    print("-" * 40)
    print(f"Imóvel selecionado: {orcamento.tipo_imovel.capitalize()}")
    print(f"Valor do Aluguel Mensal: R$ {aluguel_final:.2f}")
    print(f"Taxa de Contrato: 2.000,00 (pago em {orcamento.parcelas_contrato}x de R$ {valor_parc_contrato:.2f})")
    print("-" * 40)

    # Executa a geração do arquivo solicitado
    orcamento.gerar_csv_orcamento()