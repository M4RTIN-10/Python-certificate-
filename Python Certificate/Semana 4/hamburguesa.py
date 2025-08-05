def hacer_hamburguesa(tipo, *ingredientes):
    """
    Prepara una hamburguesa personalizada con los ingredientes especificados.
    
    Args:
        tipo (str): Tipo de hamburguesa ('simple', 'doble', 'triple', etc.)
        *ingredientes: Variable número de ingredientes adicionales (queso, tocino, etc.)
    
    Returns:
        str: Descripción de la hamburguesa creada
    """
  
    if not ingredientes:
        print("- Sin ingredientes adicionales (hamburguesa básica)")
        hamburguesa_rapida(tipo)
    else:
        print(f"\nHacer hamburguesa {tipo} con los siguientes agregados:")
        for ingrediente in ingredientes:
            print(f"- {ingrediente}")
    
    return f"Hamburguesa {tipo} con {len(ingredientes)} ingredientes extra"

def hamburguesa_rapida(tipo):
    """Prepara una hamburguesa simple con ingredientes por defecto"""
    return hacer_hamburguesa(tipo, "lechuga", "tomate", "mayonesa")