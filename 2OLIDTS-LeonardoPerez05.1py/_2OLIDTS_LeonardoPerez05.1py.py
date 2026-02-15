from typing import List, Iterable
import logging


logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)

DEFAULT_NEW_BIRDS: List[str] = ["Guacamaya", "Periquitos Australianos", "Cacatua"]
DEFAULT_REMOVE_COUNT = 4


def mostrar_lista(birds: Iterable[str], encabezado: str = "Lista de aves") -> None:
    """Muestra el contenido de una secuencia de aves de forma legible."""
    lista = ", ".join(birds) if any(True for _ in birds) else "(vacia)"
    logger.info("%s: %s", encabezado, lista)


def agregar_aves(original: List[str], nuevas: Iterable[str] = DEFAULT_NEW_BIRDS) -> List[str]:
    """Devuelve una nueva lista con las aves agregadas al final.
    
    No modifica la lista original.
    """
    result = original + list(nuevas)
    mostrar_lista(result, encabezado="Los valores de la lista despues de insertar")
    return result


def eliminar_ultimas(original: List[str], cantidad: int = DEFAULT_REMOVE_COUNT) -> List[str]:
    """Devuelve una nueva lista tras eliminar las ultimas `cantidad` aves.
    
    Si `cantidad` es mayor que la longitud, devuelve una lista vacia y registra una advertencia.
    No modifica la lista original.
    """
    if cantidad <= 0:
        logger.warning("Cantidad a eliminar debe ser > 0. Se devuelve la lista original sin cambios.")
        return original.copy()

    if cantidad >= len(original):
        logger.warning(
            "Se solicito eliminar %d elementos pero la lista tiene %d. Se devolvera lista vacia.",
            cantidad,
            len(original),
        )
        mostrar_lista([], encabezado="Los valores de la lista despues de eliminar")
        return []

    result = original[:-cantidad]
    mostrar_lista(result, encabezado="Los valores de la lista despues de eliminar")
    return result


def main() -> None:
    aves_iniciales: List[str] = ["Loro gris", "Paloma de Diamante", "Loro verde"]
    mostrar_lista(aves_iniciales, encabezado="Los valores de la lista original")

    con_nuevas = agregar_aves(aves_iniciales)
    final = eliminar_ultimas(con_nuevas)

    mostrar_lista(final, encabezado="Estado final de la lista")


if __name__ == "__main__":
    main()
