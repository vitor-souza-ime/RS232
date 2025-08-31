# RS-232 Signal Visualization

Este repositório contém um script em **Python** que simula e plota o sinal digital (TTL) e o sinal elétrico (RS-232) correspondente de uma transmissão serial assíncrona.  

O objetivo é demonstrar a representação gráfica dos bits transmitidos em uma comunicação **RS-232** a **9600 bps**, incluindo START-BIT, bits de dados e STOP-BIT.

---

## Arquivo principal
- `main.py`

---

## Como funciona
O código define uma sequência de bits de entrada (`entrada_binaria`) e gera dois gráficos:
1. **Sinal TTL** – representando os bits como níveis lógicos `0` e `1`.  
2. **Sinal RS-232** – convertendo os níveis lógicos em tensões elétricas de **+12V (nível lógico 0)** e **-12V (nível lógico 1)**, como no padrão físico RS-232.

---

## Tecnologias utilizadas
- [Python 3](https://www.python.org/)  
- [NumPy](https://numpy.org/)  
- [Matplotlib](https://matplotlib.org/)  

---

## Como executar

Clone o repositório:

```bash
git clone https://github.com/vitor-souza-ime/RS232
cd RS232
````

Crie um ambiente virtual (opcional, mas recomendado):

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute o script:

```bash
python main.py
```

---

## Exemplo de entrada

```python
entrada_binaria = [
    [0,0,1,0,0,1,1,0,0,1],
    [0,1,1,0,0,1,1,0,0,1],
    [0,0,1,0,0,1,1,0,0,1]
]
```

---

## Exemplo de saída

O programa irá gerar dois gráficos:

* **Sinal TTL (níveis lógicos)**
* **Sinal RS-232 (tensões elétricas de ±12V)**

---

## Estrutura do repositório

```
RS232/
│── main.py
│── requirements.txt   # Dependências do projeto
│── README.md          # Documentação
```

