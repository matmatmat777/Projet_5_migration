import math
import pandas as pd
from src.ingest.app import normalize_name

def test_title_case_et_espaces():
    assert normalize_name("  JASmINe   aGuIlaR ") == "Jasmine Aguilar"
    assert normalize_name("\t  jean  dupont\t") == "Jean Dupont"

def test_mc_et_o_apostrophe():
    assert normalize_name("mcdonald") == "McDonald"
    assert normalize_name("MCARTHUR") == "McArthur"
    assert normalize_name("o'neil") == "O'Neil"
    assert normalize_name("  O'CONNOR ") == "O'Connor"

def test_caracteres_bizarres_et_virgules():
    assert normalize_name("  maria ,  lopez") == "Maria Lopez"
    assert normalize_name(",,,  anna   ") == "Anna"

def test_valeurs_vides():
    assert normalize_name("") == ""
    assert normalize_name(None) == ""
    # pandas NaN se retrouve parfois
    assert normalize_name(str(pd.NA)) != ""  # renvoie "None" si passé en str, on s'assure juste que ça ne crash pas
