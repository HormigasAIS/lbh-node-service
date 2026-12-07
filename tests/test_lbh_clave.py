import os
import shutil
import sys
import tempfile
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
import lbh_clave  # noqa: E402

VIEJA = "hormigasais-" + "soberano-2026"
VARS = ("LBH_SECRET_KEY", "LBH_SECRET_FILE")


class TestClave(unittest.TestCase):
    def setUp(self):
        self.antes = {v: os.environ.pop(v, None) for v in VARS}
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)
        for v, val in self.antes.items():
            if val is None:
                os.environ.pop(v, None)
            else:
                os.environ[v] = val

    def _archivo(self, texto, modo=0o600):
        p = os.path.join(self.tmp, "k")
        with open(p, "w", encoding="utf8") as f:
            f.write(texto)
        os.chmod(p, modo)
        os.environ["LBH_SECRET_FILE"] = p

    def test_entorno_tiene_prioridad(self):
        os.environ["LBH_SECRET_KEY"] = "x" * 20
        self.assertEqual(lbh_clave.cargar_clave(), "x" * 20)

    def test_archivo_600(self):
        self._archivo("y" * 24 + "\n")
        self.assertEqual(lbh_clave.cargar_clave(), "y" * 24)

    def test_archivo_con_permisos_abiertos_se_rechaza(self):
        self._archivo("y" * 24, 0o644)
        with self.assertRaises(SystemExit):
            lbh_clave.cargar_clave()

    def test_sin_clave_no_arranca(self):
        os.environ["LBH_SECRET_FILE"] = os.path.join(self.tmp, "no-existe")
        with self.assertRaises(SystemExit):
            lbh_clave.cargar_clave()

    def test_clave_corta_se_rechaza(self):
        self._archivo("corta")
        with self.assertRaises(SystemExit):
            lbh_clave.cargar_clave()

    def test_clave_solo_espacios_se_rechaza(self):
        self._archivo("     \n  ")
        with self.assertRaises(SystemExit):
            lbh_clave.cargar_clave()

    def test_clave_vieja_no_esta_en_el_codigo(self):
        for rel in (
            "lbh_sensor.py",
            "xoxo_contrato_interno.py",
            "lbh_clave.py",
            os.path.join("interface", "rest", "handler", "validate_handler.go"),
        ):
            with open(os.path.join(RAIZ, rel), encoding="utf8") as f:
                self.assertNotIn(VIEJA, f.read(), rel)


if __name__ == "__main__":
    unittest.main()
