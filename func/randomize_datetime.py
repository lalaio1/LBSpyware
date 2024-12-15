import datetime
import random

def randomize_datetime():
    data_hoje = datetime.datetime.now()  
    data_inicio_normal = data_hoje - datetime.timedelta(days=7)
    data_fim_normal = data_hoje 
    data_maxima_permitida = min(data_fim_normal, data_hoje)
    data_aleatoria = data_inicio_normal + datetime.timedelta(days=random.randint(0, (data_maxima_permitida - data_inicio_normal).days))
    probabilidade_horario_aleatorio = 0.2 
    probabilidade_horario_normal = 1 - probabilidade_horario_aleatorio  
    
    if random.random() < probabilidade_horario_aleatorio:
        hora = random.randint(0, 23)
        minuto = random.randint(0, 59)
        segundo = random.randint(0, 59)
    else:
        hora = random.choice([12, 8, 16]) 
        minuto = random.randint(0, 59)
        segundo = random.randint(0, 59)
    
    data_modificacao = datetime.datetime(
        year=data_aleatoria.year,
        month=data_aleatoria.month,
        day=data_aleatoria.day,
        hour=hora,
        minute=minuto,
        second=segundo
    )
    
    novo_tempo_modificacao = data_modificacao.timestamp()
    
    return novo_tempo_modificacao
