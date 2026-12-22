# coding: utf-8

from __future__ import unicode_literals

import time
import uno
import re
from datetime import datetime
from com.sun.star.beans import PropertyValue as pv
# Pré-filtre : nombre/slash/nombre/slash/nombre → très probablement une date
DATE_LIKE = re.compile(r'^\d{1,4}[-/.]\d{1,2}[-/.]\d{1,4}$')

def recreate_array_formulas(*args):
    doc = XSCRIPTCONTEXT.getDocument()
    sheet = doc.CurrentController.ActiveSheet
    ranges = sheet.queryContentCells(16)
    formules = []
    vus = set()
    # getCells() s'appelle sur ranges (XSheetCellRanges), pas sur une plage unique
    cells_enum = ranges.getCells().createEnumeration()
    while cells_enum.hasMoreElements():
        cell = cells_enum.nextElement()
        # Développer jusqu'à la matrice complète
        cursor = sheet.createCursorByRange(cell)
        cursor.collapseToCurrentArray()
        formule = cursor.getArrayFormula()
        if formule == "":
            continue
        addr = cursor.getRangeAddress()
        cle = (addr.Sheet, addr.StartColumn, addr.StartRow)
        if cle in vus:
            continue
        vus.add(cle)
        if formule.startswith("{") and formule.endswith("}"):
            formule = formule[1:-1]
        oCell = sheet.getCellByPosition(addr.StartColumn, addr.StartRow)
        formules.append((oCell, formule))
    # Suppression des anciennes matrices
    for i in range(ranges.getCount()):
        r = ranges.getByIndex(i)
        if r.ArrayFormula != "":
            r.clearContents(16)
    # Reconstruction
    for oCell, formule in formules:
        set_array_formula(oCell, formule)

def set_array_formula(oRange, arrayFormula):
    """
    Insère une formule matricielle dans une plage Calc.
    Retourne la plage matricielle effectivement créée.
    Compatible avec LibreOffice / Apache OpenOffice.
    """
    oDoc = oRange.Spreadsheet.DrawPage.Forms.Parent
    oController = oDoc.CurrentController
    # Sauvegarde de la sélection initiale
    selection_old = oController.Selection
    oCell = oRange.getCellByPosition(0, 0)
    try:
        # Suppression de l'ancienne formule matricielle
        if oCell.getArrayFormula() != "":
            oCur = oCell.Spreadsheet.createCursorByRange(oCell)
            oCur.collapseToCurrentArray()
            oCur.setArrayFormula("")
        # Conversion de la formule en syntaxe locale
        formula = arrayFormula
        if not formula.startswith("="):
            formula = "=" + formula
        oCell.setFormula(formula)
        localFormula = oCell.FormulaLocal
        # Création du Dispatcher
        oDisp = XSCRIPTCONTEXT.ctx.ServiceManager.createInstance(
            "com.sun.star.frame.DispatchHelper" )
        # Positionnement sur la cellule de départ
        prop = pv()
        prop.Name = "ToPoint"
        prop.Value = oCell.AbsoluteName.split(".")[-1]
        oDisp.executeDispatch( oController.Frame, ".uno:GoToCell", "", 0, (prop,) )
        # Insertion de la formule matricielle
        prop = pv()
        prop.Name = "Formula"
        prop.Value = localFormula
        oDisp.executeDispatch( oController.Frame, ".uno:InsertMatrix", "", 0, (prop,) )
        # Récupération de la plage matricielle créée
        oCur = oCell.Spreadsheet.createCursorByRange(oCell)
        oCur.collapseToCurrentArray()
        return oCur
    finally:
        # Restauration de la sélection initiale
        oController.select(selection_old)
        
def convert_selection_to_array_formulas(*args):
    """
    Convertit chaque cellule sélectionnée (continue ou disjointe)
    en formule matricielle indépendante via le Dispatcher (.uno:InsertMatrix),
    équivalent à Ctrl+Shift+Enter cellule par cellule.
    """
    doc = XSCRIPTCONTEXT.getDocument()
    controller = doc.getCurrentController()
    selection = controller.getSelection()

    # Créer DispatchHelper correctement
    ctx = uno.getComponentContext()
    smgr = ctx.getServiceManager()
    dispatcher = smgr.createInstanceWithContext(
        "com.sun.star.frame.DispatchHelper", ctx
    )

    cells = []
    if selection.supportsService("com.sun.star.sheet.SheetCellRanges"):
        ranges = selection.getRangeAddresses()
        sheet = controller.getActiveSheet()
        for addr in ranges:
            cell_range = sheet.getCellRangeByPosition(
                addr.StartColumn, addr.StartRow,
                addr.EndColumn, addr.EndRow
            )
            for r in range(addr.EndRow - addr.StartRow + 1):
                for c in range(addr.EndColumn - addr.StartColumn + 1):
                    cells.append(cell_range.getCellByPosition(c, r))
    elif selection.supportsService("com.sun.star.sheet.SheetCellRange"):
        for r in range(selection.getRows().getCount()):
            for c in range(selection.getColumns().getCount()):
                cells.append(selection.getCellByPosition(c, r))
    else:
        print("[Error] Please select one or more cells")
        return

    converted = 0
    skipped = 0

    for cell in cells:
        formula = cell.getFormula()
        if not formula or not formula.startswith("="):
            skipped += 1
            continue

        try:
            # Sélectionner la cellule
            controller.select(cell)

            # Récupérer la formule au format local (nom de fonction local)
            local_formula = cell.getPropertyValue("FormulaLocal")

            # Exécuter .uno:InsertMatrix (équivalent Ctrl+Shift+Enter)
            # pv est ici l'alias de com.sun.star.beans.PropertyValue
            prop = pv()
            prop.Name = "Formula"
            prop.Value = local_formula
            props = (prop,)
            dispatcher.executeDispatch(
                controller.Frame, ".uno:InsertMatrix", "", 0, props
            )
            converted += 1
        except Exception as e:
            print("[Error] %s : %s" % (cell.AbsoluteName, e))
            skipped += 1

    print("[Completed] %d cell(s) converted, %d skipped(s)" % (converted, skipped))

def simulate_data_entry(*args):

    doc = XSCRIPTCONTEXT.getDocument()
    # Mémoriser l'état initial du calcul automatique
    calcul_auto = doc.isAutomaticCalculationEnabled()
    # Vérification de l'existence des trois plages nommées
    noms_requis = ["plage_simu", "colDépart", "délaiCar"]

    noms = doc.NamedRanges

    for nom in noms_requis:
        if not noms.hasByName(nom):
            return

    # Lecture des paramètres
    plage_source = noms.getByName("plage_simu").getReferredCells()
    cellule_depart = noms.getByName("colDépart").getReferredCells()
    cellule_delai = noms.getByName("délaiCar").getReferredCells()

    colonne_depart = cellule_depart.getString()
    delai = cellule_delai.getValue()

    # Vérification des paramètres
    if not colonne_depart or delai < 0:
        return

    fa = XSCRIPTCONTEXT.ctx.ServiceManager.createInstance(
        "com.sun.star.sheet.FunctionAccess"
    )

    controller = doc.CurrentController
    frame = controller.Frame
    window = frame.ContainerWindow
    toolkit = window.getToolkit()
    feuille = controller.ActiveSheet

    # Lecture des données
    donnees = plage_source.getDataArray()

    # Conversion de la colonne Excel en numéro (base 0)
    def numero_colonne(colonne):
        resultat = 0
        for caractere in colonne.strip().upper():
            if not caractere.isalpha():
                raise ValueError("Colonne de départ invalide")
            resultat = resultat * 26 + ord(caractere) - 64
        return resultat - 1

    try:
        col_depart = numero_colonne(colonne_depart)
    except ValueError:
        return


     # Saisie progressive
    def saisir(cellule, texte):
        try:
            texte = unicode(texte)  # Python 2
        except NameError:
            texte = str(texte)     # Python 3
        resultat = ""
        controller.select(cellule)
        # Création du Dispatcher
        oDisp = XSCRIPTCONTEXT.ctx.ServiceManager.createInstance(
            "com.sun.star.frame.DispatchHelper" )
        # Entrer en mode édition
        oDisp.executeDispatch(controller.getFrame(),".uno:EnterEditMode",
        "", 0, () )
        for caractere in texte:
            resultat += caractere
            cellule.setString(resultat)
            debut = time.time()
            while time.time() - debut < delai:
                toolkit.reschedule()
                time.sleep(0.01)
    
    try: 
        # Suspendre le calcul automatique
        doc.enableAutomaticCalculation(False)       
        # Traitement des lignes
        for enregistrement in donnees:

            # Première colonne : numéro de ligne cible
            ligne = int(enregistrement[0])

            if ligne <= 0:
                continue

            # Colonnes suivantes : données à écrire
            for index, valeur in enumerate(enregistrement[1:]):

                colonne = col_depart + index

                cellule = feuille.getCellByPosition(
                    colonne,
                    ligne - 1
                )

                # Ignorer les cellules vides
                if valeur is None or valeur == "":
                    continue

                saisir(cellule, valeur)
                # Conversion éventuelle en nombre ou en date
                try:
                    float(valeur)
                    cellule.NumberFormat = 0
                    cellule.setValue(valeur)
                except ValueError:
                    pass                
                try:
                    if DATE_LIKE.match(valeur):
                        date_val = fa.callFunction("DATEVALUE",(valeur,))
                        cellule.setValue(date_val)
                        cellule.NumberFormat = 37
                except:
                    pass
    finally:
        # Restaurer l'état initial
        doc.enableAutomaticCalculation(calcul_auto)
        # Recalculer une seule fois à la fin, si nécessaire
        if calcul_auto:
            doc.calculateAll()
        # Position finale
        controller.select(feuille.getCellRangeByName("A1"))

g_exportedScripts = (
    recreate_array_formulas,
    simulate_data_entry,
    convert_selection_to_array_formulas,
)
