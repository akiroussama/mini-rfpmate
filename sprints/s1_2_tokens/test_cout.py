"""S1.2 · Les tests. Rien à modifier ici : faites-les passer en écrivant `cout.py`.

Les prix de ces tests sont des prix d'exemple : 2 par million de tokens en entrée,
8 par million en sortie.
"""

import pytest

from .cout import cout_appel, estimer_tokens, tient_dans_la_fenetre, tokens_factures

PRIX_ENTREE, PRIX_SORTIE = 2.00, 8.00


@pytest.mark.parametrize(
    ("texte", "attendu"),
    [("", 0), ("abcd", 1), ("abcde", 2), ("x" * 30_000, 7_500)],
)
def test_l_estimation_compte_un_token_pour_quatre_caracteres_arrondi_au_dessus(texte, attendu):
    assert estimer_tokens(texte) == attendu


def test_le_cout_additionne_l_entree_et_la_sortie_chacune_a_son_prix():
    usage = {"prompt_tokens": 1_200, "completion_tokens": 150, "total_tokens": 1_350}
    assert cout_appel(usage, PRIX_ENTREE, PRIX_SORTIE) == pytest.approx(0.0036)


def test_un_million_de_tokens_en_entree_coute_le_prix_affiche():
    usage = {"prompt_tokens": 1_000_000, "completion_tokens": 0, "total_tokens": 1_000_000}
    assert cout_appel(usage, PRIX_ENTREE, PRIX_SORTIE) == pytest.approx(2.00)


def test_a_tokens_egaux_la_sortie_coute_plus_que_l_entree():
    lire = {"prompt_tokens": 500, "completion_tokens": 0, "total_tokens": 500}
    ecrire = {"prompt_tokens": 0, "completion_tokens": 500, "total_tokens": 500}
    assert cout_appel(ecrire, PRIX_ENTREE, PRIX_SORTIE) == pytest.approx(
        4 * cout_appel(lire, PRIX_ENTREE, PRIX_SORTIE)
    )


def test_envoyer_tout_le_cahier_coute_bien_plus_que_trois_passages():
    tout_le_cahier = {"prompt_tokens": 120_000, "completion_tokens": 300, "total_tokens": 120_300}
    trois_passages = {"prompt_tokens": 1_500, "completion_tokens": 300, "total_tokens": 1_800}
    cher = cout_appel(tout_le_cahier, PRIX_ENTREE, PRIX_SORTIE)
    juste = cout_appel(trois_passages, PRIX_ENTREE, PRIX_SORTIE)
    assert cher == pytest.approx(0.2424)
    assert cher > 40 * juste


def test_sans_tour_rien_n_est_facture():
    assert tokens_factures(50, []) == (0, 0)


def test_un_seul_tour_facture_la_consigne_la_question_et_la_reponse():
    assert tokens_factures(50, [(100, 80)]) == (150, 80)


def test_chaque_appel_repaie_la_consigne_et_tout_le_passe():
    # Appel 1 : 50 + 100. Appel 2 : 50 + 200 + 100. Appel 3 : 50 + 400 + 100.
    assert tokens_factures(50, [(100, 100)] * 3) == (1_050, 300)


def test_dix_tours_font_payer_dix_fois_plus_d_entree_que_dix_questions():
    entree, sortie = tokens_factures(0, [(100, 100)] * 10)
    assert entree == 10_000  # pour 1 000 tokens de questions
    assert sortie == 1_000


@pytest.mark.parametrize(
    ("entree", "reserve", "fenetre", "attendu"),
    [
        (100_000, 4_000, 128_000, True),
        (126_000, 4_000, 128_000, False),
        (124_000, 4_000, 128_000, True),  # pile à la limite : ça tient
        (300_000, 0, 128_000, False),
    ],
)
def test_l_entree_et_la_reserve_de_sortie_doivent_tenir_dans_la_fenetre(entree, reserve, fenetre, attendu):
    assert tient_dans_la_fenetre(entree, reserve, fenetre) is attendu
