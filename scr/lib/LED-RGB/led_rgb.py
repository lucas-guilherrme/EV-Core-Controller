from machine import Pin, PWM
import time

# --- Configuração dos Pinos PWM ---
# Frequência comum para controle de LEDs
frequencia = 1000

# Cria objetos PWM para cada cor
pwm_r = PWM(Pin(25), freq=frequencia)
pwm_g = PWM(Pin(26), freq=frequencia)
pwm_b = PWM(Pin(27), freq=frequencia)

# --- Lista de cores (R, G, B em porcentagem) ---
# Vamos usar algumas cores da nossa tabela
cores = [
    (100, 0, 0),     # Vermelho
    (0, 100, 0),     # Verde
    (0, 0, 100),     # Azul
    (100, 100, 0),   # Amarelo
    (0, 100, 100),   # Ciano
    (100, 0, 100),   # Magenta
    (100, 100, 100), # Branco
    (100, 50, 0),    # Laranja
]

# Função para converter porcentagem (0-100) para valor de duty cycle (0-65535)
def set_color(r_percent, g_percent, b_percent):
    """Define a cor do LED RGB usando porcentagens."""
    # A função duty_u16 espera um valor de 16 bits (0 a 65535)
    duty_r = int(r_percent / 100 * 65535)
    duty_g = int(g_percent / 100 * 65535)
    duty_b = int(b_percent / 100 * 65535)
    
    pwm_r.duty_u16(duty_r)
    pwm_g.duty_u16(duty_g)
    pwm_b.duty_u16(duty_b)

print("Iniciando ciclo de cores do LED RGB...")

# --- Loop Principal ---
while True:
    # Passa por cada cor da nossa lista
    for cor in cores:
        r, g, b = cor  # Desempacota a tupla
        print(f"Definindo cor para: R={r}%, G={g}%, B={b}%")
        set_color(r, g, b)
        time.sleep(2) # Mantém a cor por 2 segundos