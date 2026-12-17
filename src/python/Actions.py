# coding: utf-8

from __future__ import unicode_literals

import time
import uno
from com.sun.star.beans import PropertyValue as pv

def recreate_formulas(*args):
    doc = XSCRIPTCONTEXT.getDocument()
    frame = doc.CurrentController.Frame
    disp = XSCRIPTCONTEXT.ctx.ServiceManager.createInstance(
        "com.sun.star.frame.DispatchHelper")
    sheet = doc.CurrentController.ActiveSheet
    ranges = sheet.queryContentCells(16)

    formules = []
    for r in ranges:
        if r.ArrayFormula != "":
            adresse = r.getCellByPosition(0, 0).AbsoluteName
            formule = r.ArrayFormula
            if formule.startswith("{") and formule.endswith("}"):
                formule = formule[1:-1]
            formules.append((adresse, formule))

    for r in ranges:
        if r.ArrayFormula != "":
            r.clearContents(16)

    for adresse, formule in formules:
        arg = pv(Name="ToPoint", Value=adresse)
        disp.executeDispatch(frame, ".uno:GoToCell", "", 0, (arg,))
        arg = pv(Name="Formula", Value=formule)
        disp.executeDispatch(frame, ".uno:InsertMatrix", "", 0, (arg,))


def simuler_villes_dates(*args):

    doc = XSCRIPTCONTEXT.getDocument()
    fa = XSCRIPTCONTEXT.ctx.ServiceManager.createInstance(
    "com.sun.star.sheet.FunctionAccess")
    controller = doc.CurrentController
    feuille = controller.ActiveSheet

    # Temporisation entre caractères
    delai = 0.2

    # Liste des modifications
    # (ligne, ville, date)

    modifications = [
        (16, "Gap", "17/12/2026"),
        (17, "Embrun", "18/12/2026"),
        (18, "Briançon", "18/12/2026"),
        (19, "Gap", "21/12/2026"),
        (20, "la fare", "22/12/2026")
    ]

    # Accès à la fenêtre LibreOffice
    frame = controller.Frame
    window = frame.ContainerWindow
    toolkit = window.getToolkit()

    # Traitement des événements graphiques
    def rafraichir():
        toolkit.processEventsToIdle()

    # Saisie progressive
    def saisir(cellule, texte):

        resultat = ""

        controller.select(cellule)

        for caractere in texte:

            resultat += caractere
            cellule.setString(resultat)

            # Laisser LibreOffice rafraîchir l'écran
            rafraichir()

            time.sleep(delai)

        # Rafraîchissement final
        rafraichir()

    # Traitement de la liste
    for ligne, ville, date in modifications:

        # Colonne A : ville
        cellule_a = feuille.getCellRangeByName(
            "A" + str(ligne)
        )

        saisir(cellule_a, ville)

        # Colonne B : date
        cellule_b = feuille.getCellRangeByName(
            "B" + str(ligne)
        )

        saisir(cellule_b, date)
        texte = cellule_b.getString()
        if "/" in texte:
            try:
                cellule_b.setValue(fa.callFunction("DATEVALUE", (texte,)))
                cellule_b.NumberFormat = 37
            except:
                pass
    controller.select(
        feuille.getCellRangeByName("A1")
    )

    rafraichir()
    
g_exportedScripts = (
    simuler_villes_dates,
    recreate_formulas,
)
