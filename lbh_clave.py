"""Carga la clave HMAC del nodo LBH sin tenerla escrita en el codigo.

Orden: variable LBH_SECRET_KEY; si no, el archivo LBH_SECRET_FILE (por defecto
~/.lbh/secret.key). El archivo debe tener permisos 600. Sin clave valida el programa no arranca.
"""
import os
import sys


def cargar_clave():
    k = os.environ.get("LBH_SECRET_KEY", "").strip()
    if k:
        return k
    ruta = os.environ.get("LBH_SECRET_FILE") or os.path.expanduser("~/.lbh/secret.key")
    k = ""
    try:
        if os.stat(ruta).st_mode & 0o077:
            sys.exit(f"clave insegura: {ruta} debe tener permisos 600 (chmod 600 {ruta})")
        with open(ruta, encoding="utf8") as f:
            k = f.read().strip()
    except FileNotFoundError:
        pass
    if len(k) < 16:
        sys.exit(f"clave secreta no configurada: defina LBH_SECRET_KEY o cree {ruta} (minimo 16 caracteres, permisos 600)")
    return k
