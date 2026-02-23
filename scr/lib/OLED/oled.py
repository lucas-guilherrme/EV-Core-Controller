from machine import Pin, I2C
from ssd1306 import SSD1306_I2C # Importa a classe da biblioteca que adicionamos
import time

# --- Configuração do Barramento I2C ---
# Pinos SCL=22 e SDA=21 são os padrões para o I2C(0) em muitas placas ESP32.
i2c = I2C(0, scl=Pin(22), sda=Pin(21))

# --- Inicialização do Display ---
# Define a largura e altura do display em pixels
largura_oled = 128
altura_oled = 64
# Cria o objeto oled, passando as dimensões e o objeto i2c
oled = SSD1306_I2C(largura_oled, altura_oled, i2c)

print("Display OLED iniciado.")

# --- Escrevendo na Tela ---
# A lógica de escrita funciona em um "buffer" na memória.
# Primeiro, você manda todos os comandos de escrita/desenho.
# No final, você usa o comando .show() para enviar tudo para a tela de uma vez.

# 1. Limpa a tela (preenche o buffer com 0s, que é a cor preta)
oled.fill(0)

# 2. Escreve um texto. .text('string', x, y)
# Onde (x, y) é a coordenada do canto superior esquerdo do texto.
oled.text("Status do Sis.:", 0, 0)
oled.text("Operando...", 10, 16)
oled.text("Contador:", 0, 40)

# 3. Envia o conteúdo do buffer para a tela.
oled.show()

time.sleep(2)

# --- Loop Principal para conteúdo dinâmico ---
contador = 0
while True:
    # 0 = preto, 1 = branco
    oled.fill(0) # Apaga a área do contador

    oled.text("Status do Sis.:", 0, 0)
    oled.text("Operando...", 10, 16)
    oled.text("Contador:", 0, 40)
    
    # Escreve o novo valor do contador
    oled.text(str(contador), 0, 50)
    
    # Mostra a atualização na tela
    oled.show()
    
    contador += 1
    time.sleep(1)
