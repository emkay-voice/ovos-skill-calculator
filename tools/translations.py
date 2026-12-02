# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""The skill's texts in Emkay's other languages - German, Spanish, French,
Italian, Dutch, Portuguese (Brazil and Portugal), Catalan, Galician and
Basque - written into locale/ next to English and Danish.

    python tools/translations.py

Machine-assisted translations: corrections are welcome, here or through
OVOS Translate.
"""
import json
from pathlib import Path

LOCALE = Path(__file__).resolve().parents[1] / "locale"

T = {
    "de-DE": {
        "add.intent": ["was ist {a} plus {b}", "was sind {a} plus {b}", "was ist {a} und {b}"],
        "subtract.intent": ["was ist {a} minus {b}", "was sind {a} minus {b}"],
        "multiply.intent": ["was ist {a} mal {b}", "was sind {a} mal {b}", "was ist {a} multipliziert mit {b}"],
        "divide.intent": ["was ist {a} geteilt durch {b}", "was sind {a} geteilt durch {b}"],
        "percentage.intent": ["was sind {a} prozent von {b}", "wie viel sind {a} prozent von {b}"],
        "square.intent": ["was ist {a} zum quadrat", "was ist {a} hoch zwei"],
        "square_root.intent": ["was ist die wurzel aus {a}", "was ist die quadratwurzel von {a}"],
        "division_by_zero.dialog": ["durch null kann ich nicht teilen"],
        "negative_square_root.dialog": ["die wurzel aus einer negativen zahl kann ich so nicht ziehen, dafür bräuchte man imaginäre zahlen"],
        "numbers_not_understood.dialog": ["die zahlen habe ich nicht verstanden"],
        "result.dialog": ["das ist {result}", "das macht {result}"],
        "_skill": {"name": "Taschenrechner",
                   "description": "Ein Taschenrechner - rechnen, Prozent, Quadrat und Wurzel per Stimme. Vollständig offline.",
                   "examples": ["was ist 15 mal 23", "was ist die wurzel aus 144", "was sind 20 prozent von 150"]},
    },
    "es-ES": {
        "add.intent": ["cuánto es {a} más {b}", "cuánto son {a} más {b}", "cuánto es {a} y {b}"],
        "subtract.intent": ["cuánto es {a} menos {b}", "cuánto son {a} menos {b}"],
        "multiply.intent": ["cuánto es {a} por {b}", "cuánto son {a} por {b}", "cuánto es {a} multiplicado por {b}"],
        "divide.intent": ["cuánto es {a} dividido entre {b}", "cuánto es {a} entre {b}"],
        "percentage.intent": ["cuánto es el {a} por ciento de {b}", "cuánto es {a} por ciento de {b}"],
        "square.intent": ["cuánto es {a} al cuadrado"],
        "square_root.intent": ["cuál es la raíz cuadrada de {a}", "cuánto es la raíz de {a}"],
        "division_by_zero.dialog": ["no puedo dividir entre cero"],
        "negative_square_root.dialog": ["no puedo sacar así la raíz cuadrada de un número negativo, harían falta números imaginarios"],
        "numbers_not_understood.dialog": ["no entendí esos números"],
        "result.dialog": ["son {result}", "es {result}"],
        "_skill": {"name": "Calculadora",
                   "description": "Una calculadora - operaciones, porcentajes, cuadrados y raíces por voz. Totalmente sin conexión.",
                   "examples": ["cuánto es 15 por 23", "cuál es la raíz cuadrada de 144", "cuánto es el 20 por ciento de 150"]},
    },
    "fr-FR": {
        "add.intent": ["combien font {a} plus {b}", "combien fait {a} plus {b}", "combien font {a} et {b}"],
        "subtract.intent": ["combien font {a} moins {b}", "combien fait {a} moins {b}"],
        "multiply.intent": ["combien font {a} fois {b}", "combien fait {a} fois {b}", "combien font {a} multiplié par {b}"],
        "divide.intent": ["combien font {a} divisé par {b}", "combien fait {a} divisé par {b}"],
        "percentage.intent": ["combien font {a} pour cent de {b}", "combien fait {a} pour cent de {b}"],
        "square.intent": ["combien fait {a} au carré", "combien font {a} au carré"],
        "square_root.intent": ["quelle est la racine carrée de {a}", "combien fait la racine de {a}"],
        "division_by_zero.dialog": ["je ne peux pas diviser par zéro"],
        "negative_square_root.dialog": ["je ne peux pas prendre ainsi la racine carrée d'un nombre négatif, il faudrait des nombres imaginaires"],
        "numbers_not_understood.dialog": ["je n'ai pas compris ces nombres"],
        "result.dialog": ["ça fait {result}", "c'est {result}"],
        "_skill": {"name": "Calculatrice",
                   "description": "Une calculatrice - calculs, pourcentages, carrés et racines à la voix. Entièrement hors ligne.",
                   "examples": ["combien font 15 fois 23", "quelle est la racine carrée de 144", "combien font 20 pour cent de 150"]},
    },
    "it-IT": {
        "add.intent": ["quanto fa {a} più {b}", "quanto è {a} più {b}", "quanto fa {a} e {b}"],
        "subtract.intent": ["quanto fa {a} meno {b}", "quanto è {a} meno {b}"],
        "multiply.intent": ["quanto fa {a} per {b}", "quanto è {a} per {b}", "quanto fa {a} moltiplicato per {b}"],
        "divide.intent": ["quanto fa {a} diviso {b}", "quanto è {a} diviso per {b}"],
        "percentage.intent": ["quanto è il {a} per cento di {b}", "quanto fa il {a} per cento di {b}"],
        "square.intent": ["quanto fa {a} al quadrato", "quanto è {a} al quadrato"],
        "square_root.intent": ["qual è la radice quadrata di {a}", "quanto fa la radice di {a}"],
        "division_by_zero.dialog": ["non posso dividere per zero"],
        "negative_square_root.dialog": ["non posso calcolare così la radice quadrata di un numero negativo, servirebbero i numeri immaginari"],
        "numbers_not_understood.dialog": ["non ho capito quei numeri"],
        "result.dialog": ["fa {result}", "è {result}"],
        "_skill": {"name": "Calcolatrice",
                   "description": "Una calcolatrice - calcoli, percentuali, quadrati e radici a voce. Completamente offline.",
                   "examples": ["quanto fa 15 per 23", "qual è la radice quadrata di 144", "quanto è il 20 per cento di 150"]},
    },
    "nl-NL": {
        "add.intent": ["hoeveel is {a} plus {b}", "wat is {a} plus {b}", "hoeveel is {a} en {b}"],
        "subtract.intent": ["hoeveel is {a} min {b}", "wat is {a} min {b}"],
        "multiply.intent": ["hoeveel is {a} keer {b}", "wat is {a} keer {b}", "hoeveel is {a} maal {b}"],
        "divide.intent": ["hoeveel is {a} gedeeld door {b}", "wat is {a} gedeeld door {b}"],
        "percentage.intent": ["hoeveel is {a} procent van {b}", "wat is {a} procent van {b}"],
        "square.intent": ["hoeveel is {a} in het kwadraat", "wat is {a} kwadraat"],
        "square_root.intent": ["wat is de wortel van {a}", "wat is de vierkantswortel van {a}"],
        "division_by_zero.dialog": ["ik kan niet door nul delen"],
        "negative_square_root.dialog": ["de wortel van een negatief getal kan ik zo niet trekken, daar zijn imaginaire getallen voor nodig"],
        "numbers_not_understood.dialog": ["die getallen heb ik niet verstaan"],
        "result.dialog": ["dat is {result}", "dat wordt {result}"],
        "_skill": {"name": "Rekenmachine",
                   "description": "Een rekenmachine - rekenen, procenten, kwadraten en wortels met je stem. Volledig offline.",
                   "examples": ["hoeveel is 15 keer 23", "wat is de wortel van 144", "hoeveel is 20 procent van 150"]},
    },
    "pt-PT": {
        "add.intent": ["quanto é {a} mais {b}", "quanto são {a} mais {b}", "quanto é {a} e {b}"],
        "subtract.intent": ["quanto é {a} menos {b}", "quanto são {a} menos {b}"],
        "multiply.intent": ["quanto é {a} vezes {b}", "quanto são {a} vezes {b}", "quanto é {a} multiplicado por {b}"],
        "divide.intent": ["quanto é {a} a dividir por {b}", "quanto é {a} dividido por {b}"],
        "percentage.intent": ["quanto é {a} por cento de {b}", "quanto são {a} por cento de {b}"],
        "square.intent": ["quanto é {a} ao quadrado"],
        "square_root.intent": ["qual é a raiz quadrada de {a}", "quanto é a raiz de {a}"],
        "division_by_zero.dialog": ["não consigo dividir por zero"],
        "negative_square_root.dialog": ["não consigo tirar assim a raiz quadrada de um número negativo, seriam precisos números imaginários"],
        "numbers_not_understood.dialog": ["não percebi esses números"],
        "result.dialog": ["dá {result}", "é {result}"],
        "_skill": {"name": "Calculadora",
                   "description": "Uma calculadora - contas, percentagens, quadrados e raízes por voz. Totalmente offline.",
                   "examples": ["quanto é 15 vezes 23", "qual é a raiz quadrada de 144", "quanto é 20 por cento de 150"]},
    },
    "ca-ES": {
        "add.intent": ["quant fa {a} més {b}", "quant és {a} més {b}", "quant fa {a} i {b}"],
        "subtract.intent": ["quant fa {a} menys {b}", "quant és {a} menys {b}"],
        "multiply.intent": ["quant fa {a} per {b}", "quant és {a} per {b}", "quant fa {a} multiplicat per {b}"],
        "divide.intent": ["quant fa {a} dividit per {b}", "quant és {a} entre {b}"],
        "percentage.intent": ["quant és el {a} per cent de {b}", "quant fa el {a} per cent de {b}"],
        "square.intent": ["quant fa {a} al quadrat", "quant és {a} al quadrat"],
        "square_root.intent": ["quina és l'arrel quadrada de {a}", "quant fa l'arrel de {a}"],
        "division_by_zero.dialog": ["no puc dividir per zero"],
        "negative_square_root.dialog": ["no puc fer així l'arrel quadrada d'un nombre negatiu, caldrien nombres imaginaris"],
        "numbers_not_understood.dialog": ["no he entès aquests números"],
        "result.dialog": ["fa {result}", "és {result}"],
        "_skill": {"name": "Calculadora",
                   "description": "Una calculadora - càlculs, percentatges, quadrats i arrels amb la veu. Totalment fora de línia.",
                   "examples": ["quant fa 15 per 23", "quina és l'arrel quadrada de 144", "quant és el 20 per cent de 150"]},
    },
    "gl-ES": {
        "add.intent": ["canto é {a} máis {b}", "canto son {a} máis {b}", "canto é {a} e {b}"],
        "subtract.intent": ["canto é {a} menos {b}", "canto son {a} menos {b}"],
        "multiply.intent": ["canto é {a} por {b}", "canto son {a} por {b}", "canto é {a} multiplicado por {b}"],
        "divide.intent": ["canto é {a} dividido entre {b}", "canto é {a} entre {b}"],
        "percentage.intent": ["canto é o {a} por cento de {b}", "canto é {a} por cento de {b}"],
        "square.intent": ["canto é {a} ao cadrado"],
        "square_root.intent": ["cal é a raíz cadrada de {a}", "canto é a raíz de {a}"],
        "division_by_zero.dialog": ["non podo dividir entre cero"],
        "negative_square_root.dialog": ["non podo sacar así a raíz cadrada dun número negativo, farían falta números imaxinarios"],
        "numbers_not_understood.dialog": ["non entendín eses números"],
        "result.dialog": ["son {result}", "é {result}"],
        "_skill": {"name": "Calculadora",
                   "description": "Unha calculadora - contas, porcentaxes, cadrados e raíces coa voz. Totalmente sen conexión.",
                   "examples": ["canto é 15 por 23", "cal é a raíz cadrada de 144", "canto é o 20 por cento de 150"]},
    },
    "eu-ES": {
        "add.intent": ["zenbat da {a} gehi {b}", "zenbat dira {a} gehi {b}"],
        "subtract.intent": ["zenbat da {a} ken {b}", "zenbat dira {a} ken {b}"],
        "multiply.intent": ["zenbat da {a} bider {b}", "zenbat dira {a} bider {b}"],
        "divide.intent": ["zenbat da {a} zati {b}", "zenbat dira {a} zati {b}"],
        "percentage.intent": ["zenbat da {b} zenbakiaren ehuneko {a}"],
        "square.intent": ["zenbat da {a} ber bi", "zenbat da {a} karratua"],
        "square_root.intent": ["zein da {a} zenbakiaren erro karratua", "zenbat da {a} zenbakiaren erroa"],
        "division_by_zero.dialog": ["ezin dut zeroz zatitu"],
        "negative_square_root.dialog": ["ezin dut horrela zenbaki negatibo baten erro karratua atera, zenbaki irudikariak beharko lirateke"],
        "numbers_not_understood.dialog": ["ez ditut zenbaki horiek ulertu"],
        "result.dialog": ["{result} da", "emaitza {result} da"],
        "_skill": {"name": "Kalkulagailua",
                   "description": "Kalkulagailu bat - kalkuluak, ehunekoak, karratuak eta erroak ahotsez. Konexiorik gabe.",
                   "examples": ["zenbat da 15 bider 23", "zein da 144 zenbakiaren erro karratua"]},
    },
}
T["pt-BR"] = dict(T["pt-PT"], **{
    "divide.intent": ["quanto é {a} dividido por {b}", "quanto são {a} dividido por {b}"],
    "negative_square_root.dialog": ["não consigo tirar assim a raiz quadrada de um número negativo, precisaria de números imaginários"],
    "numbers_not_understood.dialog": ["não entendi esses números"],
    "_skill": {"name": "Calculadora",
               "description": "Uma calculadora - contas, porcentagens, quadrados e raízes por voz. Totalmente offline.",
               "examples": ["quanto é 15 vezes 23", "qual é a raiz quadrada de 144", "quanto é 20 por cento de 150"]}})


def main():
    en = json.loads((LOCALE / "en-US" / "skill.json").read_text(encoding="utf-8"))
    for lang, files in T.items():
        folder = LOCALE / lang
        folder.mkdir(exist_ok=True)
        for name, lines in files.items():
            if not name.startswith("_"):
                (folder / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
        meta = dict(en)
        meta.update(files["_skill"])
        (folder / "skill.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(lang, "done")


if __name__ == "__main__":
    main()
