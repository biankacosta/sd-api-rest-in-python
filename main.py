import requests


class CalculadoraRest:
    def __init__(self):
        self.base_url = "https://calculadora-fxpc.onrender.com/operation"

    def ver_operacoes(self):
        response = requests.get("https://calculadora-fxpc.onrender.com/operations")
        if response.status_code == 200:
            return response.jsonStrin()
        else:
            return f"Erro: {response.status_code}, {response.text}"

    def operacao(self, operation, param1, param2):
        url = f"{self.base_url}/{operation}/{param1}/{param2}"

        response = requests.post(url)

        if response.status_code == 200:
            return response.json().get('result')
        else:
            return f"Erro: {response.status_code}, {response.text}"

    def soma(self, param1, param2):
        return self.operacao("soma", param1, param2)

    def subtracao(self, param1, param2):
        return self.operacao("subtracao", param1, param2)

    def multiplicacao(self, param1, param2):
        return self.operacao("multiplicacao", param1, param2)

    def divisao(self, param1, param2):
        return self.operacao("divisao", param1, param2)


if __name__ == "__main__":
    calculadora = CalculadoraRest()

    # Exemplo de uso:
    print("Operações disponíveis:", calculadora.ver_operacoes())
    print("Soma: 10 + 5 =", calculadora.soma(10, 5))
    print("Subtração: 10 - 5 =", calculadora.subtracao(10, 5))
    print("Multiplicação: 10 * 5 =", calculadora.multiplicacao(10, 5))
    print("Divisão: 10 / 5 =", calculadora.divisao(10, 5))