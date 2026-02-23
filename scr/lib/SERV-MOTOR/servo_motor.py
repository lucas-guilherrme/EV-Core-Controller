# Autor: Lucas Guilherme

#---------------------------: imports ---------------------------
from machine import Pin, PWM
import time
from PINOS import pinagem as pin


# Cria o objeto PWM
servo = PWM(Pin(pin.PIN_SER_MOTOR), freq=pin.FRE_SER_MOTOR)

# --- Função de Controle ---
# Esta função converte um ângulo (0-180) na duração de pulso correta em 16-bits
def mover_servo(angulo):
    """Move o servo para um ângulo específico."""
    if 0 <= angulo <= 180:
        # A faixa de duty cycle para servos (0-180 graus) em um sistema de 16-bits (0-65535)
        # e frequência de 50Hz corresponde a aproximadamente 1638 a 8140.
        # Esta fórmula faz a conversão.
        duty_u16 = int(1638 + (angulo / 180) * (8140 - 1638))
        servo.duty_u16(duty_u16)
    else:
        print("Ângulo fora da faixa (0-180)")
