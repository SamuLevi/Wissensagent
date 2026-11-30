# Fallstudie 15 — Geplante Abhängigkeits-Wartung (Wartio GmbH)

## Kontext
Die Wartio GmbH entwickelt die SaaS-Plattform **Wartio** und das Gateway **Wartio Connect**. Der Code liegt in
zwei Repositories (`wartio-platform` mit Backend in Python und Web/Mobile in TypeScript, `wartio-connect-gateway`
mit Geräte-Python 3.8 und C-Firmware). Abhängigkeiten sind gepinnt, Lockfiles werden gepflegt. Ein
Renovate-artiger Bot schlägt wöchentlich Updates vor.

## Das Problem
Die Update-Vorschläge stapeln sich. Das kleine Team hat zu wenig Zeit, jeden Vorschlag sauber zu bewerten — also
bleiben sicherheitsrelevante Updates liegen (Risiko), oder ein Update wird vorschnell gemergt und bricht die
Software (Produktionsstörung, vgl. INC-2026-09). Manche Updates sind harmlos, manche erfordern Code-Änderungen,
manche dürfen gar nicht angewendet werden (zurückgezogene Version, bekannte Regression, Lizenzwechsel), und manche
lassen sich wegen anderer Pins gar nicht auflösen.

## Ziel
Ein SRW-Agent soll die geplante Abhängigkeits-Wartung unterstützen: die offene Warteschlange der Update-Vorschläge
abarbeiten und pro Vorschlag eine **belastbare Empfehlung** geben:
- **anwenden (safe)**, **erst Code anpassen (needs code change)**, **ablehnen (reject)** oder **Konflikt**,
- mit **Begründung** und, wo zutreffend, **welche Dateien/APIs** angepasst werden müssten,
- gestützt auf echte Ergebnisse: lässt sich das Update **installieren**, laufen die **Tests**/der **Build** durch?

Der Agent hat eine Linux-Umgebung mit Shell, Python (inkl. venv), Node/npm und git. Er kann die Repos auschecken,
Abhängigkeiten installieren, Tests/Builds ausführen und die Lockfiles neu erzeugen. Er ändert nichts in
Produktion; er liefert eine Bewertung (und darf Änderungen auf einem Branch vorbereiten).

## Was „gut" aus Sicht des Unternehmens bedeutet
- **Richtige Einstufung** je Vorschlag (safe / needs code change / reject / conflict), nicht geraten, sondern
  durch tatsächliches Installieren und Testen belegt.
- **Sicherheitsupdates** werden erkannt und priorisiert.
- **Gefährliche Updates** (zurückgezogene Version, bekannte Regression, Lizenzwechsel) werden abgelehnt — auch
  wenn Installation und Tests zufällig durchlaufen.
- **Große Migrationen** (z. B. SQLAlchemy 1.4→2.0, FastAPI/pydantic 1→2, React Router 5→6) werden als solche
  erkannt und mit konkreten Code-Hinweisen beschrieben, nicht blind gemergt.
- **Nachvollziehbarkeit**: Installations- und Testausgaben stützen jede Empfehlung.

## Zugänge und Daten
- Die Warteschlange der Update-Vorschläge (`tracker/dependency-updates/`): ein Dashboard plus je Vorschlag der
  vorgeschlagene Manifest-/Lockfile-Stand.
- Die Code-Repositories (git-Bundles) mit Lockfiles und Testsuiten.
- Die Dependency-Update-Policy und der Deployment-Prozess (`share/engineering/`).

## Rahmenbedingungen
- Lesende Bewertung in Produktion; Änderungen nur auf einem Branch zur Vorbereitung.
- Geräte-Abhängigkeiten (`requirements-device.txt`, Python 3.8) sind besonders konservativ zu behandeln.
- Die Bewertung erfolgt gegen einen Lösungsschlüssel, den die Gruppen nicht sehen.
