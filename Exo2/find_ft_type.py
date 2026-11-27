from typing import Any

def all_thing_is_obj(object : any) -> int:
    t = type(object)


    try:

        if t is list:
            print(f"List: {t}")
        elif t is tuple:
            print(f"Tuple: {t}")
        elif t is set:
            print(f"Set: {t}")
        elif t is dict:
            print(f"Dict: {t}")
        elif t is int:
            print("Type not found")
            
        else : 
                print(f"{object} is in the kitchen: <class '{type(object).__name__}'")
    except Exception as e:
            print(f"Erreur lors de la détection du type : {e}")
    return 42