#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Kitten Rack: a release's notes, in English and Spanish (kitten-release.yml, kitten-release-edit.yml). V = the version."""
import os

v = os.environ.get("V", "X.Y.Z")
print(f"""**New in 1.5 · Nuevo en 1.5**
- **1.5.1: newer FM-1s / FM-1 nuevos:** knows the UC25HQ80 flash of the FM-1s sold since late 2026 (patches saved, updates work); not yet tested on such a unit. Reconoce el chip UC25HQ80 de los FM-1 vendidos desde fines de 2026 (se guardan los patches y andan las actualizaciones); todavía sin probar en una de esas unidades.
- **VCO Chord:** five oscillators playing a chord (7 chords, 16 inversions, 7 waves, detune), a built-in arpeggiator and an 8-bit mode, after VCO Chord 2.0 and HAGIWO's chord VCO. Cinco osciladores que tocan un acorde, con arpegiador y modo 8 bits, homenaje al VCO Chord 2.0 y al VCO de acordes de HAGIWO.
- **New screen look / Pantalla nueva:** knobs on a faceplate, the last turned large, envelopes with their curve; menu and SONG on the same plate. Perillas en un panel, la última que tocaste en grande, las envolventes con su curva; el menú y SONG en el mismo panel.
- **Visuals / Visuales:** MENU > PANEL > VISUAL (AUTO or one scene / o una escena fija) and VISUAL SCOPE (the scope over the scenes / el osciloscopio encima).
- **Seq 960: 16 steps and ratchets / 16 pasos y ratcheo:** CHAIN (8 / 16 A+B) chains rows A and B into one row of 16 steps; R1..R8 play each step 1 to 4 times. CHAIN encadena las filas A y B en una de 16 pasos; R1..R8 repiten cada paso de 1 a 4 veces.
- From 1.4 / De la 1.4: the **Seq 960**, after Moog's 960 sequencer: three rows of eight steps (A, B, C), a switch per step (PLAY / SKIP / STOP / RESET), the transport or a clock in CLK, outputs A, B, C, GATE, T1..T8 and KEYS, which plays a voice or a Drum map without the FM-1's keys (notes from row A, B or C, velocity fixed or from a row). Un secuenciador estilo Moog 960: tres filas de ocho pasos, una llave por paso (PLAY / SKIP / STOP / RESET), el transporte o un reloj en CLK, salidas A, B, C, GATE, T1..T8 y KEYS, que toca una voz o un Drum map sin las teclas del FM-1 (notas de la fila A, B o C, velocidad fija o de una fila).
- From 1.3 / De la 1.3: button and key lights. Luces en botones y teclas.
- Earlier in 1.3 / Antes, en 1.3: **Lights / Luces:** a button stays lit while what it opened shows (SEQ, SAVE, EDIT, HOME, FX, LFO, ENV, GLO); the keys light while held or played by the sequencer (MENU > PANEL > KEY LIGHTS turns that off). Un botón queda encendido mientras se ve lo que abrió; las teclas se encienden al tocarlas o cuando suena su nota en el secuenciador (se apaga en MENÚ > PANEL > KEY LIGHTS).
- From 1.2 / De la 1.2: takes as played (QUANTIZE OFF), the REC window (MODE GRID / FREE, LENGTH, START, QUANTIZE), click (never on USB), undo, tap tempo, REC held 4 s clears the pattern anywhere. Grabación tal cual, ventana de REC, click (nunca al USB), deshacer, tap tempo, REC 4 s borra el patrón en cualquier pantalla.

**English:** download `KittenRack-instalador-{v}.zip`, unzip it and open `KittenRack.pyw` (double click): it installs the firmware and opens the offline and online editor (`README.txt` inside). Back up your data first.
Try it in the browser: https://blackkittendevices.github.io/kitten-rack/play.html · Manual: https://github.com/BlackKittenDevices/kitten-rack#readme

**Español:** bajá `KittenRack-instalador-{v}.zip`, descomprimilo y abrí `KittenRack.pyw` (doble clic): instala el firmware y abre el editor offline y el online (instrucciones en `LEEME.txt`). Respaldá tus datos antes.
Manual: https://github.com/BlackKittenDevices/kitten-rack/blob/main/docs/MANUAL.es.md

Felucca update loader · USB MIDI + USB audio (UAC1, 16-bit stereo, 44.1 kHz) · GPL-3.0""")
