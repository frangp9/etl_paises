from datetime import datetime

def transform(data):
    """
    transformamos la data de restcountries
    """
    transform_data = []
    for country in data:
        nombre = f"{country['name']['common']}"
        capital = country['capital'][0] if 'capital' in country and country['capital'] else None    
        region = country['region']
        poblacion = country['population']
        transform_data.append((nombre,capital,region,poblacion))
    return transform_data