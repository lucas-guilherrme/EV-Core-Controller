from machine import Pin, PWM
import time

# --- Configuração do Buzzer ---
# Define o pino onde o buzzer está conectado
pino_buzzer = 25
# Cria o objeto PWM
buzzer = PWM(Pin(pino_buzzer))

# --- Dicionário de Notas (Frequências em Hz) ---
# Define as frequências para as notas que vamos usar
NOTAS = {
    'F#4': 370, 'G4': 392, 'A4': 440, 'B4': 494, 
    'C5': 523, 'D5': 587
}
SILENCIO = 0

# --- A Melodia ---
# Uma lista de tuplas, onde cada tupla é (nota, duração_em_ms)
melodia = [
    (NOTAS['G4'], 250), (NOTAS['A4'], 250), (NOTAS['B4'], 250), (NOTAS['C5'], 250),
    (NOTAS['D5'], 500), (NOTAS['C5'], 250), (NOTAS['B4'], 500), (NOTAS['A4'], 250),
    (NOTAS['G4'], 500), (NOTAS['B4'], 250), (NOTAS['A4'], 500), (NOTAS['G4'], 250),
    (NOTAS['F#4'], 500), (NOTAS['G4'], 500)
]

def tocar(frequencia, duracao_ms):
    """Função para tocar uma nota com uma dada frequência e duração."""
    if frequencia > 0:
        # Define a frequência da nota
        buzzer.freq(frequencia)
        # Define o volume (duty cycle 50%)
        buzzer.duty_u16(int(65535 * 0.5))
    
    # Mantém a nota pela duração especificada
    time.sleep_ms(duracao_ms)
    
    # Silencia o buzzer após a nota
    buzzer.duty_u16(0)
    # Pequena pausa entre as notas para não emendar
    time.sleep_ms(50)

# --- Toca a Melodia ---
print("Iniciando a melodia...")
for nota, duracao in melodia:
    tocar(nota, duracao)

print("Melodia finalizada.")
# Desliga o PWM ao final
buzzer.deinit()