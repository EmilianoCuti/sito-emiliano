"""Test della sezione a parte "News in diretta" (post dei cron finanza).

Esegui:  python -m unittest discover -s tests -v
Il parser/importer usa fixture temporanee; il test di build copia il progetto
in una cartella temporanea e scrive solo lì (--out / sito/).
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

POST_ESEMPIO = """📌 FINANZA OGGI — giovedì 19 novembre 2026, 18:00 (CET) — finestra 14:00-18:00

• Anthropic ha debuttato al Nasdaq: valutazione di 1.500 miliardi di dollari. (15:30, Guardian Tech)

• Apertura indicata del 25% sopra il prezzo di collocamento. (15:43, Bloomberg Markets)

📊 SINTESI MERCATO
• Anthropic esordisce al Nasdaq; l'oro resta sotto pressione.

🔮 PROSPETTIVA
• Da seguire la prima seduta di Anthropic e la tenuta del mercato obbligazionario.

— Fonti: Guardian Tech, Bloomberg Markets
"""


class TestParser(unittest.TestCase):
    def test_parse_campi(self):
        import add_diretta as D
        v = D.parse_post(POST_ESEMPIO, data="2026-11-19", ora="18:00")
        self.assertEqual(v["data"], "2026-11-19")
        self.assertEqual(v["ora"], "18:00")
        self.assertEqual(v["finestra"], "14:00-18:00")
        self.assertEqual(len(v["voci"]), 2)
        self.assertEqual(v["voci"][0]["ora"], "15:30")
        self.assertEqual(v["voci"][0]["fonte"], "Guardian Tech")
        self.assertIn("1.500 miliardi", v["voci"][0]["testo"])
        self.assertNotIn("(15:30", v["voci"][0]["testo"])
        self.assertIn("Anthropic esordisce", v["sintesi"])
        self.assertIn("prima seduta", v["prospettiva"])
        self.assertEqual(v["fonti"], ["Guardian Tech", "Bloomberg Markets"])
        self.assertEqual(v["slug"], "2026-11-19-1800")

    def test_parse_senza_orario_filename(self):
        import add_diretta as D
        v = D.parse_post(POST_ESEMPIO)
        self.assertEqual(v["ora"], "18:00")
        self.assertEqual(v["data"], "2026-11-19")

    def test_parse_sintesi_senza_mercato_e_senza_finestra(self):
        # Edizione 16/12/2026 ore 10: intestazione "ore 10", nessuna
        # finestra dichiarata, sezione "📊 SINTESI" (senza MERCATO).
        import add_diretta as D
        post = POST_ESEMPIO.replace("📊 SINTESI MERCATO", "📊 SINTESI")
        post = post.replace(" — finestra 14:00-18:00", "")
        v = D.parse_post(post, data="2026-11-19", ora="10:00")
        self.assertEqual(v["finestra"], "")
        self.assertIn("Anthropic esordisce", v["sintesi"])
        self.assertIn("prima seduta", v["prospettiva"])
        self.assertEqual(len(v["voci"]), 2)
        # il campo testo conserva il post integrale, non l'ultima voce
        self.assertEqual(v["testo"], post.strip())

    def test_nome_file(self):
        import add_diretta as D
        self.assertEqual(D.da_nome_file("fb_post_2026-11-19_1800.txt"),
                         ("2026-11-19", "18:00"))
        self.assertIsNone(D.da_nome_file("fb_post_text_backup_pre18_20261119.txt"))


def edizione(data, ora, marker=""):
    return {"slug": "%s-%s" % (data, ora.replace(":", "")), "data": data,
            "ora": ora, "finestra": "", "voci": [], "sintesi": marker,
            "prospettiva": "", "fonti": []}


class TestUnione(unittest.TestCase):
    def test_dedup_per_data_ora(self):
        import add_diretta as D
        a = D.parse_post(POST_ESEMPIO, data="2026-11-19", ora="18:00")
        b = D.parse_post(POST_ESEMPIO, data="2026-11-19", ora="18:00")
        c = D.parse_post(POST_ESEMPIO, data="2026-11-19", ora="14:00")
        out = D.unisci([], a)
        out = D.unisci(out, b)  # stessa edizione: non duplica
        out = D.unisci(out, c)
        self.assertEqual(len(out), 2)
        # ordinamento: più recente in testa
        self.assertEqual(out[0]["ora"], "18:00")
        self.assertEqual(out[1]["ora"], "14:00")

    def test_ritenzione_tre_edizioni(self):
        import add_diretta as D
        self.assertEqual(D.MAX_EDIZIONI, 3)
        out = []
        for data, ora in [("2026-12-12", "20:00"), ("2026-12-14", "18:00"),
                          ("2026-12-15", "10:00")]:
            out = D.unisci(out, edizione(data, ora))
        self.assertEqual([(n["data"], n["ora"]) for n in out],
                         [("2026-12-15", "10:00"), ("2026-12-14", "18:00"),
                          ("2026-12-12", "20:00")])
        # quarta edizione (la più recente): la più vecchia viene cancellata
        out = D.unisci(out, edizione("2026-12-15", "18:00"))
        self.assertEqual([(n["data"], n["ora"]) for n in out],
                         [("2026-12-15", "18:00"), ("2026-12-15", "10:00"),
                          ("2026-12-14", "18:00")])

    def test_aggiornamento_edizione_esistente_non_cancella_altre(self):
        import add_diretta as D
        out = [edizione("2026-12-15", "10:00"), edizione("2026-12-14", "18:00"),
               edizione("2026-12-12", "20:00")]
        out = D.unisci(out, edizione("2026-12-14", "18:00", marker="aggiornata"))
        self.assertEqual(len(out), 3)
        self.assertEqual([n["data"] for n in out],
                         ["2026-12-15", "2026-12-14", "2026-12-12"])
        self.assertEqual(out[1]["sintesi"], "aggiornata")

    def test_ordinamento_robusto_ora_senza_zero(self):
        import add_diretta as D
        out = D.ordina_e_taglia([edizione("2026-12-15", "9:00"),
                                 edizione("2026-12-15", "10:00"),
                                 edizione("2026-12-15", "18:00"),
                                 edizione("2026-12-14", "18:00")])
        self.assertEqual([n["ora"] for n in out], ["18:00", "10:00", "9:00"])


class TestRender(unittest.TestCase):
    def test_index_e_redirect_legacy(self):
        import add_diretta as D
        import build as B
        notizie = [D.parse_post(POST_ESEMPIO, data="2026-11-19", ora="18:00")]
        site = B.leggi_json("content/site.json")
        page = B.diretta_index(site, notizie)
        self.assertIn("News in diretta", page)
        self.assertIn("1.500 miliardi", page)
        self.assertIn("Guardian Tech", page)
        # vecchia collocazione: rimando alla nuova sezione
        redirect = B.diretta_redirect(site)
        self.assertIn("../news-in-diretta/", redirect)


class TestBuildSezioneDiretta(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="sito-diretta-")
        shutil.copytree(ROOT, self.tmp, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns(".git", "sito", "__pycache__", "*.pyc"))
        import add_diretta as D
        notizie = [D.parse_post(POST_ESEMPIO, data="2026-11-19", ora="18:00")]
        with open(os.path.join(self.tmp, "content", "diretta.json"), "w", encoding="utf-8") as fh:
            json.dump({"diretta": notizie}, fh, ensure_ascii=False)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_diretta_sezione_a_parte_non_in_finanza(self):
        out = os.path.join(self.tmp, "sito")
        r = subprocess.run([sys.executable, os.path.join(self.tmp, "build.py"), "--out", out],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        # Finanza: solo articoli, nessun blocco/card della diretta
        # (il nome resta solo nella navigazione, come voce di sezione)
        with open(os.path.join(out, "finanza", "index.html"), encoding="utf-8") as fh:
            fin = fh.read()
        self.assertNotIn("diretta-card", fin)
        self.assertNotIn("1.500 miliardi", fin)
        self.assertIn("news-in-diretta/", fin)  # voce in navigazione
        # sezione a parte con le edizioni
        with open(os.path.join(out, "news-in-diretta", "index.html"), encoding="utf-8") as fh:
            news = fh.read()
        self.assertIn("News in diretta", news)
        self.assertIn("1.500 miliardi", news)
        # rimando legacy dai vecchi link
        with open(os.path.join(out, "finanza", "diretta.html"), encoding="utf-8") as fh:
            self.assertIn("../news-in-diretta/", fh.read())
        # home: card della nuova sezione con conteggio edizioni
        with open(os.path.join(out, "index.html"), encoding="utf-8") as fh:
            home = fh.read()
        self.assertIn("news-in-diretta/", home)
        self.assertIn("1 edizione", home)
        for sez in ("ai", "informatica"):
            with open(os.path.join(out, sez, "index.html"), encoding="utf-8") as fh:
                self.assertNotIn("diretta-card", fh.read(), sez)


class TestBuildReale(unittest.TestCase):
    """Build sul repo reale: edizioni presenti nella nuova sezione."""

    def test_sezione_con_edizioni_reali(self):
        out = tempfile.mkdtemp(prefix="sito-diretta-vuoto-")
        try:
            r = subprocess.run([sys.executable, os.path.join(ROOT, "build.py"), "--out", out],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            with open(os.path.join(out, "finanza", "index.html"), encoding="utf-8") as fh:
                fin = fh.read()
            self.assertNotIn("diretta-card", fin)
            with open(os.path.join(out, "news-in-diretta", "index.html"), encoding="utf-8") as fh:
                news = fh.read()
            self.assertIn("News in diretta", news)
            # ritenzione: al massimo 3 edizioni sul sito
            self.assertLessEqual(news.count('class="diretta-card"'), 3)
            with open(os.path.join(out, "index.html"), encoding="utf-8") as fh:
                self.assertIn("edizioni", fh.read())
            with open(os.path.join(out, "finanza", "diretta.html"), encoding="utf-8") as fh:
                self.assertIn("../news-in-diretta/", fh.read())
            for sez in ("ai", "informatica"):
                with open(os.path.join(out, sez, "index.html"), encoding="utf-8") as fh:
                    self.assertNotIn("diretta-card", fh.read(), sez)
        finally:
            shutil.rmtree(out, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
