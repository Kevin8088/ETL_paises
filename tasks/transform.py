from datetime import datetime

def transform(data):
    """
    transformamos la data de randomuser
    """
    transform_data = []
    
    for country  in data:
        nombre = country ['name']['official'] 
        capital = country['capital'][0] if country['capital'] else None
        region = country['region']  
        poblacion = country['population']
        transform_data.append((nombre,capital,region,poblacion))
        
    return transform_data