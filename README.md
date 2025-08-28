# Simulador da Mega-Sena em Python

Este projeto é um **simulador da Mega-Sena** em Python. O usuário pode escolher entre **6 e 20 números** (de 1 a 60), e o programa sorteia **6 números oficiais**, verificando quantos foram acertados.

---

## ✨ Funcionalidades

* Usuário escolhe quantos números deseja jogar (6 a 20)
* Usuário escolhe os números (sem repetição, entre 1 e 60)
* Programa sorteia 6 números únicos (Mega-Sena)
* Mostra os números do usuário, sorteados e a quantidade de acertos
* Exibe mensagem se o usuário fez:

  * **Sena** (6 acertos)
  * **Quina** (5 acertos)
  * **Quadra** (4 acertos)
  * ou nenhum prêmio

---

## ✅ Pré-requisitos

* Python **3.8+** instalado

---

## 🚀 Como executar

1. Salve o código no arquivo `mega.py`
2. No terminal, execute:

   ```bash
   python mega.py
   ```

---

## 🖥️ Uso

Exemplo de execução:

```
=== Simulador da Mega-Sena ===
Quantos números deseja escolher? (entre 6 e 20): 6
Digite o 1º número (1 a 60): 5
Digite o 2º número (1 a 60): 12
Digite o 3º número (1 a 60): 23
Digite o 4º número (1 a 60): 34
Digite o 5º número (1 a 60): 45
Digite o 6º número (1 a 60): 56

=== Resultado do Jogo ===
Seus números:     [5, 12, 23, 34, 45, 56]
Sorteados:        [3, 12, 23, 30, 45, 59]
Você acertou 3 número(s): [12, 23, 45]
Infelizmente, não houve prêmios desta vez.
```

---

## 📌 Observações

* Os números escolhidos pelo usuário não podem se repetir.
* O sorteio é feito com `random.sample()`, garantindo que os números não se repitam.
* É apenas um **simulador** (não faz apostas reais).

---

## 👤 Autoria

**Karin Costha** – @Karin\_Costha
