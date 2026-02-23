<div align="center">

# EV-Management System

<div/>

---
<div align="justify">

## **Introdução**

O EV-Management System (Sistema de Gerenciamento de Veículo Elétrico) é um projeto de sistemas embarcados focado na integração de controle, segurança e eficiência energética para a mobilidade elétrica. O sistema atua como uma ECU (Unidade de Controle Eletrônico) centralizada, projetada para gerenciar subsistemas críticos de um protótipo veicular.

O projeto une três pilares fundamentais da **Engenharia Elétrica:**

    1. Gerenciamento de Energia (BESS): Monitoramento térmico contínuo e proteção de células de bateria para evitar falhas críticas.

    2. Eletrônica de Potência e Tração: Lógica de comutação para frenagem regenerativa, otimizando o consumo de energia através da detecção de dinâmica veicular.

    3. Segurança Ativa e HMI: Assistência de manobra via sensores ultrassônicos e uma interface homem-máquina (HMI) em tempo real para o condutor.

O sistema fica dividido em três subsistemas:
     * Subsistema de Proteção e Frenagem
     * Subsistema de Interface e Atuação
     * Subsistema de Manobra

---

## **Componentes**

O projeto conta com os seguintes componentes presentes na tabela 1 juntamente com a explicação de suas respectivas funções dentro do projeto.

<div/>

| **Componentes** | **Função no Sistema Integrado** |
| :---: | :--- |
| Acelerômetro |Detecta se o carro está acelerando ou freando para decidir o estado do Relé. |
| S. Temperatura | Proteção térmica do sistema de potência (BESS).|
| S. Ultrassônico | Assistente de manobra ativado em baixas velocidades. |
| Relé | Simula a chave de conexão do banco de baterias ou modo regenerativo. |
| Servo Motor | Simula o controle de torque ou válvula de arrefecimento. |
| Display I2C | Dashboard com Temperatura, Distância e Status do Sistema. |
| Buzzer/LED RGB |Interface Homem-Máquina (HMI) para alertas de segurança.|

<div align="justify">

## **Descrições**
---
1. **Subsistema de Proteção e Frenagem**

    * Ação: O Acelerômetro detecta a frenagem do veículo.

    * Controle: O Relé comuta para simular a entrada do modo de regeneração de energia para a bateria.

    * Segurança: O Sensor de Temperatura monitora o banco de baterias durante essa carga. Se a temperatura subir demais, o Relé desarma o sistema (Safe State) e o Buzzer emite um alerta crítico.

2. **Subsistema de Interface e Atuação**

    * Visualização: O Display I2C mostra a temperatura da bateria e o estado atual (Tração, Frenagem ou Alerta).

    * Feedback Visual: O LED RGB indica o estado da bateria 
        * Verde: OK
        * Vermelho: Superaquecimento 
        * Azul: Regenerando 
        * Branco: Tracionando

    * Mecânica: O Servo Motor atua como um "flap" de refrigeração para as baterias.

3. **Subsistema de Manobra**

    * Ação: Enquanto o carro está em baixa velocidade (detectado pelo acelerômetro), o Sensor Ultrassônico monitora a proximidade de objetos.

    * Alerta: O Buzzer emite bipes pulsados caso haja algo no caminho durante a manobra de ré.

## **Diagrama de blocos**
---
Abaixo encontra-se o diagrama de blocos do sistema juntamente com os subsistemas descritos anteriormente.

<div>

<div align="center">

![EV-Management System](Assets/EV-Management-System.png)

<div/>

<div align="justify">

## **Diagrama de Conexões (Pinout)**
---

1. **Barramento I2C (Compartilhado)**
    * Componente: Display LED I2C.
    * Pinos: Conecta-se aos pinos SDA e SCL do microcontrolador.

*Nota:* Vários dispositivos I2C podem usar os mesmos dois fios, desde que tenham endereços diferentes.

2. Sensores (Entradas Digitais/Analógicas/I2C)
    * Sensor Ultrassônico: 2 Pinos Digitais (Trigger e Echo).
    * Acelerômetro (MPU6050): Também usa o barramento I2C (SDA/SCL).
    * S. Temperatura (DHT): 1 Pino Digital com resistor pull-up.

3. Atuadores e HMI (Saídas)
    * Servo Motor: 1 Pino Digital (PWM).
    * Relé: 1 Pino Digital (aciona o transistor de chaveamento do relé)
    * Buzzer: 1 Pino Digital (ou PWM para diferentes tons).
    * LED RGB: 3 Pinos Digitais (R, G, B), preferencialmente PWM para misturar cores.
    * LED Simples: 1 Pino Digital.

<div>

<div align="center">

![EV-Management-System-Esquema-Elétrico](Assets/EV-Management-System-Esquema-Elétrico.png)

<div>

## Organização do diretório 
---

''' 
EV-Management-System/
├── docs/               # Documentação técnica e diagramas
│   ├── images/         # Imagens e prints do projeto
│   └── schematics/     # Diagramas de blocos e esquemáticos (PDF/PNG)
├── firmware/           # Código-fonte para o Microcontrolador
│   ├── src/            # Arquivos .ino ou .cpp
│   ├── include/        # Cabeçalhos (.h) se necessário
│   └── libraries/      # Bibliotecas específicas utilizadas
├── hardware/           # Arquivos de projeto de hardware
│   └── pcb/            # Arquivos do KiCad/EasyEDA (se houver)
├── simulation/         # Scripts de análise (Python/MATLAB)
│   ├── control_sim.py  # Simulação da Função de Transferência (Control+SymPy)
│   └── plots/          # Gráficos de resposta ao degrau gerados
├── .gitignore          # Arquivo para ignorar arquivos temporários
├── LICENSE             # Licença do projeto (ex: MIT)
└── README.md           # Página principal com introdução e instruções
'''

