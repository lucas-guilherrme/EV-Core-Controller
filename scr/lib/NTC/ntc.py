from machine import Pin, ADC
from math import log
import time

# --- Configuração do ADC ---
# O NTC está conectado ao pino 34
adc_pin = ADC(Pin(34))
# Configura a atenuação para ler a faixa completa de 0-3.3V
adc_pin.atten(ADC.ATTN_11DB)

# --- Constantes do NTC (verifique o datasheet do seu componente!) ---
# Resistência do resistor em série no divisor de tensão
R_DIVISOR = 10000  # 10k Ohms
# Resistência nominal do NTC a 25°C
R_NOMINAL = 10000  # 10k Ohms
# Temperatura nominal em Kelvin (25°C + 273.15)
TEMP_NOMINAL_K = 298.15
# Fator Beta (β) do NTC
BETA = 3950

# --- Loop Principal ---
while True:
    # 1. Lê o valor bruto do ADC (0-4095)
    valor_adc = adc_pin.read()

    # 2. Converte o valor do ADC para a resistência atual do NTC
    # Primeiro, calcula a tensão no pino
    tensao = (valor_adc / 4095) * 3.3
    # Depois, usa a fórmula do divisor de tensão para encontrar a resistência do NTC
    # Cuidado para não dividir por zero se a tensão for 3.3V
    if tensao == 3.3:
        # Se a tensão é máxima, a resistência do NTC é muito baixa (próxima de 0)
        # para evitar a divisão por zero, usamos um valor muito pequeno.
        resistencia_ntc = 0.00001
    else:
        resistencia_ntc = (tensao * R_DIVISOR) / (3.3 - tensao)

    # 3. Aplica a Equação do Fator Beta para calcular a temperatura em Kelvin
    # Fórmula: 1/T = 1/T₀ + (1/β) * ln(R/R₀)
    # Reorganizando: T = 1 / ( (1/T₀) + (1/β) * ln(R/R₀) )
    temp_kelvin = 1 / ( (1 / TEMP_NOMINAL_K) + (1 / BETA) * log(resistencia_ntc / R_NOMINAL) )
    
    # 4. Converte de Kelvin para Celsius
    temp_celsius = temp_kelvin - 273.15

    # Exibe o resultado no monitor serial
    print(f"Valor ADC: {valor_adc} | Resistência: {resistencia_ntc:.0f} Ohms | Temperatura: {temp_celsius:.2f} °C")
    
    # Aguarda um segundo antes da próxima leitura
    time.sleep(1)